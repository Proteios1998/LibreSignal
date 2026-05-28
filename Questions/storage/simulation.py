"""
Cloud Storage System — Your Implementation
==========================================
Implement the solution() function below. All operations arrive as a list of
string lists (queries). Each query is a list whose first element is the
operation name, followed by its arguments.

Run tests level by level:
    pytest test_storage.py::TestLevel1 -v
    pytest test_storage.py::TestLevel2 -v
    pytest test_storage.py::TestLevel3 -v
    pytest test_storage.py::TestLevel4 -v

Or run all at once:
    pytest test_storage.py -v
"""

from typing import Optional


class StorageSystem:
    def __init__(self):
        # TODO: initialise your data structures here
        pass

    # ------------------------------------------------------------------
    # Level 1
    # ------------------------------------------------------------------

    def add_file(self, name: str, size: int) -> str:
        # TODO
        pass

    def get_file_size(self, name: str) -> str:
        # TODO
        pass

    def delete_file(self, name: str) -> str:
        # TODO
        pass

    # ------------------------------------------------------------------
    # Level 2
    # ------------------------------------------------------------------

    def get_n_largest(self, prefix: str, n: int) -> str:
        # TODO
        pass

    # ------------------------------------------------------------------
    # Level 3
    # ------------------------------------------------------------------

    def add_user(self, user_id: str, capacity: int) -> str:
        # TODO
        pass

    def add_file_by(self, user_id: str, name: str, size: int) -> str:
        # TODO
        pass

    def merge_user(self, user_id1: str, user_id2: str) -> str:
        # TODO
        pass

    # ------------------------------------------------------------------
    # Level 4
    # ------------------------------------------------------------------

    def backup_user(self, user_id: str) -> str:
        # TODO
        pass

    def restore_user(self, user_id: str) -> str:
        # TODO
        pass


