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


# ---------------------------------------------------------------------------
# Dispatcher — do not edit below this line
# ---------------------------------------------------------------------------

def solution(queries: list[list[str]]) -> list[str]:
    sys = WorkersSystem()
    results = []

    for query in queries:
        op = query[0]

        if op == "ADD_WORKER":
            # ADD_WORKER <workerId> <position…> <compensation>
            # position may contain spaces; compensation is the last token
            compensation = int(query[-1])
            position = " ".join(query[2:-1])
            results.append(sys.add_worker(query[1], position, compensation))

        elif op == "REGISTER":
            results.append(sys.register(query[1], int(query[2])))

        elif op == "GET":
            results.append(sys.get(query[1]))

        elif op == "TOP_N_WORKERS":
            # TOP_N_WORKERS <n> <position…>
            n = int(query[1])
            position = " ".join(query[2:])
            results.append(sys.top_n_workers(n, position))

        elif op == "PROMOTE":
            # PROMOTE <workerId> <newPosition…> <newCompensation> <startTimestamp>
            start_ts = int(query[-1])
            new_comp = int(query[-2])
            new_pos = " ".join(query[2:-2])
            results.append(sys.promote(query[1], new_pos, new_comp, start_ts))

        elif op == "CALC_SALARY":
            results.append(sys.calc_salary(query[1], int(query[2]), int(query[3])))

        elif op == "SET_DOUBLE_PAY":
            results.append(sys.set_double_pay(int(query[1]), int(query[2])))

        else:
            results.append("")

    return results
