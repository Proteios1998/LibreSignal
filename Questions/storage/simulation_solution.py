"""
Cloud Storage System — Reference Solution
==========================================
Study this AFTER attempting simulation.py on your own.
"""


class StorageSystem:
    def __init__(self):
        # files: {name: {"size": int, "owner": str}}
        self._files: dict[str, dict] = {}
        # users: {user_id: {"capacity": int, "used": int}}
        self._users: dict[str, dict] = {}
        # backups: {user_id: {name: size}}
        self._backups: dict[str, dict[str, int]] = {}

        # admin has unlimited capacity — sentinel value
        self._users["admin"] = {"capacity": float("inf"), "used": 0}

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _remaining(self, user_id: str) -> int:
        u = self._users[user_id]
        return u["capacity"] - u["used"]

    def _files_of(self, user_id: str) -> dict[str, int]:
        """Return {name: size} for all files owned by user_id."""
        return {
            name: meta["size"]
            for name, meta in self._files.items()
            if meta["owner"] == user_id
        }

    # ------------------------------------------------------------------
    # Level 1
    # ------------------------------------------------------------------

    def add_file(self, name: str, size: int) -> str:
        if name in self._files:
            return "false"
        self._files[name] = {"size": size, "owner": "admin"}
        # admin has infinite capacity — no used tracking needed
        return "true"

    def get_file_size(self, name: str) -> str:
        meta = self._files.get(name)
        return str(meta["size"]) if meta else ""

    def delete_file(self, name: str) -> str:
        meta = self._files.pop(name, None)
        if meta is None:
            return ""
        owner = meta["owner"]
        if owner in self._users and self._users[owner]["capacity"] != float("inf"):
            self._users[owner]["used"] -= meta["size"]
        return str(meta["size"])

    # ------------------------------------------------------------------
    # Level 2
    # ------------------------------------------------------------------

    def get_n_largest(self, prefix: str, n: int) -> str:
        matches = [
            (name, meta["size"])
            for name, meta in self._files.items()
            if name.startswith(prefix)
        ]
        if not matches:
            return ""
        # Sort: descending size, then ascending name for ties
        matches.sort(key=lambda x: (-x[1], x[0]))
        top = matches[:n]
        return ", ".join(f"{name}({size})" for name, size in top)

    # ------------------------------------------------------------------
    # Level 3
    # ------------------------------------------------------------------

    def add_user(self, user_id: str, capacity: int) -> str:
        if user_id in self._users:
            return "false"
        self._users[user_id] = {"capacity": capacity, "used": 0}
        return "true"

    def add_file_by(self, user_id: str, name: str, size: int) -> str:
        user = self._users.get(user_id)
        if user is None:
            return ""
        if name in self._files:
            return ""
        if user["capacity"] != float("inf") and user["used"] + size > user["capacity"]:
            return ""
        self._files[name] = {"size": size, "owner": user_id}
        user["used"] += size
        return str(self._remaining(user_id))

    def merge_user(self, user_id1: str, user_id2: str) -> str:
        if user_id1 == user_id2:
            return ""
        if user_id1 not in self._users or user_id2 not in self._users:
            return ""
        u1 = self._users[user_id1]
        u2 = self._users[user_id2]
        # Transfer files
        for name, meta in self._files.items():
            if meta["owner"] == user_id2:
                meta["owner"] = user_id1
        # Transfer remaining capacity of u2 to u1
        u2_remaining = u2["capacity"] - u2["used"]
        u1["capacity"] += u2_remaining
        # Delete u2 and its backup
        del self._users[user_id2]
        self._backups.pop(user_id2, None)
        return str(self._remaining(user_id1))

    # ------------------------------------------------------------------
    # Level 4
    # ------------------------------------------------------------------

    def backup_user(self, user_id: str) -> str:
        if user_id not in self._users:
            return ""
        snapshot = self._files_of(user_id)
        self._backups[user_id] = snapshot
        return str(len(snapshot))

    def restore_user(self, user_id: str) -> str:
        if user_id not in self._users:
            return ""

        # Delete all current files owned by this user
        current_files = list(self._files_of(user_id).keys())
        for name in current_files:
            # Free capacity
            size = self._files[name]["size"]
            if self._users[user_id]["capacity"] != float("inf"):
                self._users[user_id]["used"] -= size
            del self._files[name]

        backup = self._backups.get(user_id, {})
        restored = 0
        for name, size in backup.items():
            if name in self._files:
                # Taken by someone else — skip
                continue
            self._files[name] = {"size": size, "owner": user_id}
            if self._users[user_id]["capacity"] != float("inf"):
                self._users[user_id]["used"] += size
            restored += 1

        return str(restored)


# ---------------------------------------------------------------------------
# Dispatcher
# ---------------------------------------------------------------------------

def solution(queries: list[list[str]]) -> list[str]:
    db = StorageSystem()
    results = []

    for query in queries:
        op = query[0]

        if op == "ADD_FILE":
            results.append(db.add_file(query[1], int(query[2])))
        elif op == "GET_FILE_SIZE":
            results.append(db.get_file_size(query[1]))
        elif op == "DELETE_FILE":
            results.append(db.delete_file(query[1]))
        elif op == "GET_N_LARGEST":
            results.append(db.get_n_largest(query[1], int(query[2])))
        elif op == "ADD_USER":
            results.append(db.add_user(query[1], int(query[2])))
        elif op == "ADD_FILE_BY":
            results.append(db.add_file_by(query[1], query[2], int(query[3])))
        elif op == "MERGE_USER":
            results.append(db.merge_user(query[1], query[2]))
        elif op == "BACKUP_USER":
            results.append(db.backup_user(query[1]))
        elif op == "RESTORE_USER":
            results.append(db.restore_user(query[1]))
        else:
            results.append("")

    return results
