"""
Working Hours Register — Reference Solution
============================================
Study this AFTER attempting simulation.py on your own.
"""


class WorkersSystem:
    def __init__(self):
        # workers: {worker_id: Worker}
        self._workers: dict[str, "_Worker"] = {}
        # global double-pay intervals: list of (start, end)
        self._double_pay: list[tuple[int, int]] = []

    # ------------------------------------------------------------------
    # Level 1
    # ------------------------------------------------------------------

    def add_worker(self, worker_id: str, position: str, compensation: int) -> str:
        if worker_id in self._workers:
            return "false"
        self._workers[worker_id] = _Worker(worker_id, position, compensation)
        return "true"

    def register(self, worker_id: str, timestamp: int) -> str:
        worker = self._workers.get(worker_id)
        if worker is None:
            return "invalid_request"
        worker.register(timestamp)
        return "registered"

    def get(self, worker_id: str) -> str:
        worker = self._workers.get(worker_id)
        if worker is None:
            return ""
        return str(worker.total_time())

    # ------------------------------------------------------------------
    # Level 2
    # ------------------------------------------------------------------

    def top_n_workers(self, n: int, position: str) -> str:
        matches = [
            w for w in self._workers.values()
            if w.current_position() == position
        ]
        if not matches:
            return ""
        matches.sort(key=lambda w: (-w.total_time(), w.worker_id))
        top = matches[:n]
        return ", ".join(f"{w.worker_id}({w.total_time()})" for w in top)

    # ------------------------------------------------------------------
    # Level 3
    # ------------------------------------------------------------------

    def promote(self, worker_id: str, new_position: str,
                new_compensation: int, start_timestamp: int) -> str:
        worker = self._workers.get(worker_id)
        if worker is None:
            return "invalid_request"
        if worker.has_pending_promotion():
            return "invalid_request"
        worker.set_promotion(new_position, new_compensation, start_timestamp)
        return "success"

    def calc_salary(self, worker_id: str, start_ts: int, end_ts: int) -> str:
        worker = self._workers.get(worker_id)
        if worker is None:
            return ""
        salary = worker.calc_salary(start_ts, end_ts, self._double_pay)
        return str(salary)

    # ------------------------------------------------------------------
    # Level 4
    # ------------------------------------------------------------------

    def set_double_pay(self, start_ts: int, end_ts: int) -> str:
        self._double_pay.append((start_ts, end_ts))
        return "success"


# ---------------------------------------------------------------------------
# Worker helper class
# ---------------------------------------------------------------------------

class _Worker:
    def __init__(self, worker_id: str, position: str, compensation: int):
        self.worker_id = worker_id
        # Compensation periods: list of (position, compensation, start_of_period)
        # start_of_period = None means "from the very beginning"
        self._periods: list[dict] = [
            {"position": position, "compensation": compensation, "start": None}
        ]
        # Finished sessions: list of (enter_ts, exit_ts, compensation_at_time)
        self._sessions: list[tuple[int, int, int]] = []
        self._enter_ts: int | None = None      # None = not in office
        self._pending: dict | None = None      # pending promotion

    # -- time tracking --

    def register(self, timestamp: int) -> None:
        # Apply pending promotion on first entry at or after startTimestamp
        if self._pending and self._enter_ts is None:
            if timestamp >= self._pending["start"]:
                self._periods.append({
                    "position": self._pending["position"],
                    "compensation": self._pending["compensation"],
                    "start": timestamp,
                })
                self._pending = None

        if self._enter_ts is None:
            self._enter_ts = timestamp
        else:
            comp = self._periods[-1]["compensation"]
            self._sessions.append((self._enter_ts, timestamp, comp))
            self._enter_ts = None

    def total_time(self) -> int:
        return sum(end - start for start, end, _ in self._sessions)

    def current_position(self) -> str:
        return self._periods[-1]["position"]

    # -- promotion --

    def has_pending_promotion(self) -> bool:
        return self._pending is not None

    def set_promotion(self, position: str, compensation: int,
                      start_timestamp: int) -> None:
        self._pending = {
            "position": position,
            "compensation": compensation,
            "start": start_timestamp,
        }

    # -- salary calculation --

    def calc_salary(self, start_ts: int, end_ts: int,
                    double_pay_periods: list[tuple[int, int]]) -> int:
        total = 0
        for s_enter, s_exit, comp in self._sessions:
            # Clamp session to the query window
            lo = max(s_enter, start_ts)
            hi = min(s_exit, end_ts)
            if lo >= hi:
                continue
            # Base pay for the whole overlap
            base = (hi - lo) * comp
            # Extra pay for any double-pay overlap (capped at 1× extra)
            dp_overlap = _merge_overlap(double_pay_periods, lo, hi)
            extra = dp_overlap * comp   # 1× extra for double-pay time
            total += base + extra
        return total


# ---------------------------------------------------------------------------
# Utilities
# ---------------------------------------------------------------------------

def _merge_overlap(intervals: list[tuple[int, int]], lo: int, hi: int) -> int:
    """Return total length of the union of intervals clipped to [lo, hi]."""
    if not intervals:
        return 0
    clipped = []
    for a, b in intervals:
        a2, b2 = max(a, lo), min(b, hi)
        if a2 < b2:
            clipped.append((a2, b2))
    if not clipped:
        return 0
    # Merge overlapping intervals
    clipped.sort()
    merged = [clipped[0]]
    for a, b in clipped[1:]:
        if a < merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))
    return sum(b - a for a, b in merged)


# ---------------------------------------------------------------------------
# Dispatcher
# ---------------------------------------------------------------------------

def solution(queries: list[list[str]]) -> list[str]:
    sys = WorkersSystem()
    results = []

    for query in queries:
        op = query[0]

        if op == "ADD_WORKER":
            compensation = int(query[-1])
            position = " ".join(query[2:-1])
            results.append(sys.add_worker(query[1], position, compensation))

        elif op == "REGISTER":
            results.append(sys.register(query[1], int(query[2])))

        elif op == "GET":
            results.append(sys.get(query[1]))

        elif op == "TOP_N_WORKERS":
            n = int(query[1])
            position = " ".join(query[2:])
            results.append(sys.top_n_workers(n, position))

        elif op == "PROMOTE":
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
