"""
Working Hours Register — Your Implementation
=============================================
Implement the solution() function. All operations arrive as a list of
string lists (queries).

Run tests level by level:
    pytest test_workers.py::TestLevel1 -v
    pytest test_workers.py::TestLevel2 -v
    pytest test_workers.py::TestLevel3 -v
    pytest test_workers.py::TestLevel4 -v

Or all at once:
    pytest test_workers.py -v
"""

from typing import Optional


class WorkersSystem:
    def __init__(self):
        # TODO: initialise your data structures here
        pass

    # ------------------------------------------------------------------
    # Level 1
    # ------------------------------------------------------------------

    def add_worker(self, worker_id: str, position: str, compensation: int) -> str:
        # TODO
        pass

    def register(self, worker_id: str, timestamp: int) -> str:
        # TODO
        pass

    def get(self, worker_id: str) -> str:
        # TODO
        pass

    # ------------------------------------------------------------------
    # Level 2
    # ------------------------------------------------------------------

    def top_n_workers(self, n: int, position: str) -> str:
        # TODO
        pass

    # ------------------------------------------------------------------
    # Level 3
    # ------------------------------------------------------------------

    def promote(self, worker_id: str, new_position: str,
                new_compensation: int, start_timestamp: int) -> str:
        # TODO
        pass

    def calc_salary(self, worker_id: str,
                    start_ts: int, end_ts: int) -> str:
        # TODO
        pass

    # ------------------------------------------------------------------
    # Level 4
    # ------------------------------------------------------------------

    def set_double_pay(self, start_ts: int, end_ts: int) -> str:
        # TODO
        pass

