"""Cross-check one CommCode recovery inventory without opening its paths."""

from collections import Counter, defaultdict

DESCRIPTION = (
    "Group interrupted CommCode tasks by shared file paths and flag inconsistent "
    "recovery findings. Supply the task inventory from one workspace. No rollback."
)
_FILE = {
    "type": "object", "required": ["path", "finding"], "additionalProperties": False,
    "properties": {
        "path": {"type": "string", "minLength": 1, "maxLength": 1024},
        "finding": {"type": "string", "enum": ["task_bytes_present", "changed_or_unavailable"]},
    },
}
_TASK = {
    "type": "object", "required": ["id", "state", "finding", "canAttemptRollback"],
    "additionalProperties": False,
    "properties": {
        "id": {"type": "string", "minLength": 1, "maxLength": 64},
        "state": {"type": "string", "enum": ["applying", "needs_review", "unreadable"]},
        "finding": {"type": "string", "enum": [
            "possibly_running_in_this_session", "record_needs_manual_review",
            "guarded_rollback_candidate", "manual_review_required",
        ]},
        "headMatches": {"type": "boolean"},
        "canAttemptRollback": {"type": "boolean"},
        "files": {"type": "array", "maxItems": 100, "items": _FILE},
    },
}
SCHEMA = {
    "type": "object", "required": ["truncated", "tasks", "scanned"],
    "additionalProperties": False,
    "properties": {
        "truncated": {"type": "boolean"},
        "scanned": {"type": "integer", "minimum": 0, "maximum": 200},
        "tasks": {"type": "array", "maxItems": 200, "items": _TASK},
        "note": {"type": "string", "maxLength": 1000},
    },
}
EXAMPLE = {
    "truncated": False, "scanned": 2,
    "tasks": [
        {"id": "draft", "state": "needs_review", "headMatches": True,
         "finding": "guarded_rollback_candidate", "canAttemptRollback": True,
         "files": [{"path": "src/totals.js", "finding": "task_bytes_present"}]},
        {"id": "repair", "state": "applying", "headMatches": True,
         "finding": "possibly_running_in_this_session", "canAttemptRollback": False,
         "files": [{"path": "src/totals.js", "finding": "changed_or_unavailable"}]},
    ],
}


def analyse(data: dict) -> dict:
    tasks = data["tasks"]
    if len(tasks) > data["scanned"] or len({t["id"] for t in tasks}) != len(tasks):
        raise ValueError("Use one inventory with distinct task IDs and a consistent scan count.")
    owners = defaultdict(set)
    for task in tasks:
        for entry in task.get("files", []):
            owners[entry["path"]].add(task["id"])

    reviews = []
    for task in tasks:
        files = task.get("files", [])
        paths = Counter(entry["path"] for entry in files)
        overlapping = sorted(set().union(*(owners[p] for p in paths)) - {task["id"]})
        concerns = []
        running = task["finding"] == "possibly_running_in_this_session"
        candidate = task["finding"] == "guarded_rollback_candidate"
        if running:
            concerns.append("possibly_running")
        if task["state"] == "unreadable" or not files:
            concerns.append("missing_file_evidence")
        if task.get("headMatches") is not True:
            concerns.append("head_unconfirmed")
        if any(f["finding"] != "task_bytes_present" for f in files):
            concerns.append("changed_or_unavailable")
        if len(paths) != len(files):
            concerns.append("duplicate_file_evidence")
        if candidate != task["canAttemptRollback"] or (candidate and concerns):
            concerns.append("inconsistent_candidate")
        if overlapping:
            concerns.append("shared_paths")
        if not candidate and not concerns:
            concerns.append("application_requires_review")
        reviews.append({"id": task["id"], "concerns": concerns, "overlaps": overlapping[:5],
                        "overlap_count": len(overlapping)})
    return {
        "truncated": data["truncated"], "tasks": reviews,
        "shared_path_count": sum(len(ids) > 1 for ids in owners.values()),
        "next": (
            "Complete the scan before drawing conclusions." if data["truncated"] else
            "Check active work first. Inspect shared edits together and refresh the inventory."
            if reviews else "No interrupted tasks listed in the supplied inventory."
        ),
        "scope": "Exact paths. First five overlapping tasks shown per task. Recheck the live diff, HEAD and digests before any action.",
    }
