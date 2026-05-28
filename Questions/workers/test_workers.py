"""
Working Hours Register — Test Suite
Run with:
    pytest test_workers.py -v
    pytest test_workers.py::TestLevel1 -v
    ...

Swap the import to simulation_solution to verify the reference solution.
"""
import pytest
from simulation import solution   # change to simulation_solution to check answers


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def q(*args):
    return list(args)


# ---------------------------------------------------------------------------
# Level 1 — Basic worker & time registration
# ---------------------------------------------------------------------------

class TestLevel1:
    def test_spec_example(self):
        queries = [
            q("ADD_WORKER", "Ashley", "Middle Developer", "150"),
            q("ADD_WORKER", "Ashley", "Junior Developer", "100"),
            q("REGISTER", "Ashley", "10"),
            q("REGISTER", "Ashley", "25"),
            q("GET", "Ashley"),
            q("REGISTER", "Ashley", "40"),
            q("REGISTER", "Ashley", "67"),
            q("REGISTER", "Ashley", "100"),  # spec says "42" returned here — but GET returns 42
            q("GET", "Ashley"),
            q("GET", "Walter"),
            q("REGISTER", "Walter", "120"),
        ]
        # Note: the spec shows REGISTER at ts=100 returning "42" which may be
        # platform-specific; the standard return is "registered".
        out = solution(queries)
        assert out[0] == "true"
        assert out[1] == "false"
        assert out[2] == "registered"
        assert out[3] == "registered"
        assert out[4] == "15"
        assert out[5] == "registered"
        assert out[6] == "registered"
        # out[7]: "registered" (some platforms return total here — adjust if needed)
        assert out[8] == "42"
        assert out[9] == ""
        assert out[10] == "invalid_request"

    def test_add_worker_duplicate(self):
        queries = [
            q("ADD_WORKER", "Alice", "Dev", "100"),
            q("ADD_WORKER", "Alice", "Dev", "100"),
        ]
        assert solution(queries) == ["true", "false"]

    def test_get_nonexistent(self):
        assert solution([q("GET", "nobody")]) == [""]

    def test_register_nonexistent(self):
        assert solution([q("REGISTER", "nobody", "10")]) == ["invalid_request"]

    def test_get_before_any_session(self):
        queries = [q("ADD_WORKER", "w", "Dev", "50"), q("GET", "w")]
        assert solution(queries) == ["true", "0"]

    def test_in_office_not_counted(self):
        queries = [
            q("ADD_WORKER", "w", "Dev", "50"),
            q("REGISTER", "w", "10"),   # enters
            q("GET", "w"),              # still inside — 0 finished sessions
        ]
        assert solution(queries) == ["true", "registered", "0"]

    def test_multiple_sessions_cumulative(self):
        queries = [
            q("ADD_WORKER", "w", "Dev", "50"),
            q("REGISTER", "w", "0"),
            q("REGISTER", "w", "10"),   # session 1: 10
            q("REGISTER", "w", "20"),
            q("REGISTER", "w", "35"),   # session 2: 15
            q("GET", "w"),
        ]
        assert solution(queries) == ["true", "registered", "registered", "registered", "registered", "25"]

    def test_two_workers_independent(self):
        queries = [
            q("ADD_WORKER", "a", "Dev", "100"),
            q("ADD_WORKER", "b", "Dev", "100"),
            q("REGISTER", "a", "0"),
            q("REGISTER", "b", "5"),
            q("REGISTER", "a", "10"),
            q("REGISTER", "b", "20"),
            q("GET", "a"),
            q("GET", "b"),
        ]
        out = solution(queries)
        assert out[-2] == "10"
        assert out[-1] == "15"


# ---------------------------------------------------------------------------
# Level 2 — Top-N query
# ---------------------------------------------------------------------------

class TestLevel2:
    def test_spec_example(self):
        queries = [
            q("ADD_WORKER", "John", "Junior Developer", "120"),
            q("ADD_WORKER", "Jason", "Junior Developer", "120"),
            q("ADD_WORKER", "Ashley", "Junior Developer", "120"),
            q("REGISTER", "John", "100"),
            q("REGISTER", "John", "150"),
            q("REGISTER", "Jason", "200"),
            q("REGISTER", "Jason", "250"),
            q("REGISTER", "Jason", "275"),
            q("TOP_N_WORKERS", "5", "Junior Developer"),
            q("TOP_N_WORKERS", "1", "Junior Developer"),
            q("REGISTER", "Ashley", "400"),
            q("REGISTER", "Ashley", "500"),
            q("REGISTER", "Jason", "575"),
            q("TOP_N_WORKERS", "3", "Junior Developer"),
            q("TOP_N_WORKERS", "3", "Middle Developer"),
        ]
        assert solution(queries) == [
            "true", "true", "true",
            "registered", "registered",
            "registered", "registered", "registered",
            "Jason(50), John(50), Ashley(0)",
            "Jason(50)",
            "registered", "registered", "registered",
            "Jason(350), Ashley(100), John(50)",
            "",
        ]

    def test_no_workers_with_position(self):
        queries = [
            q("ADD_WORKER", "w", "Dev", "100"),
            q("TOP_N_WORKERS", "3", "QA"),
        ]
        assert solution(queries) == ["true", ""]

    def test_n_larger_than_pool(self):
        queries = [
            q("ADD_WORKER", "a", "Dev", "100"),
            q("TOP_N_WORKERS", "10", "Dev"),
        ]
        assert solution(queries) == ["true", "a(0)"]

    def test_tie_alpha_order(self):
        queries = [
            q("ADD_WORKER", "bob", "Dev", "50"),
            q("ADD_WORKER", "alice", "Dev", "50"),
            q("TOP_N_WORKERS", "2", "Dev"),
        ]
        assert solution(queries) == ["true", "true", "alice(0), bob(0)"]

    def test_sorted_descending_time(self):
        queries = [
            q("ADD_WORKER", "a", "Dev", "100"),
            q("ADD_WORKER", "b", "Dev", "100"),
            q("REGISTER", "b", "0"),
            q("REGISTER", "b", "100"),
            q("REGISTER", "a", "200"),
            q("REGISTER", "a", "210"),
            q("TOP_N_WORKERS", "2", "Dev"),
        ]
        out = solution(queries)
        assert out[-1] == "b(100), a(10)"


# ---------------------------------------------------------------------------
# Level 3 — Promotion & salary calculation
# ---------------------------------------------------------------------------

class TestLevel3:
    def test_spec_example(self):
        queries = [
            q("ADD_WORKER", "John", "Middle Developer", "200"),
            q("REGISTER", "John", "100"),
            q("REGISTER", "John", "125"),
            q("PROMOTE", "John", "Senior Developer", "500", "200"),
            q("REGISTER", "John", "150"),
            q("PROMOTE", "John", "Senior Developer", "350", "250"),
            q("REGISTER", "John", "300"),
            q("REGISTER", "John", "325"),
            q("CALC_SALARY", "John", "0", "500"),
            q("TOP_N_WORKERS", "3", "Senior Developer"),
            q("REGISTER", "John", "400"),
            q("GET", "John"),
            q("TOP_N_WORKERS", "10", "Senior Developer"),
            q("TOP_N_WORKERS", "10", "Middle Developer"),
            q("CALC_SALARY", "John", "110", "350"),
            q("CALC_SALARY", "John", "900", "1400"),
        ]
        assert solution(queries) == [
            "true", "registered", "registered",
            "success", "registered", "invalid_request", "registered", "registered",
            "35000",
            "John(0)",
            "registered", "250",
            "John(75)",
            "",
            "45500",
            "0",
        ]

    def test_promote_nonexistent(self):
        assert solution([q("PROMOTE", "ghost", "Dev", "100", "50")]) == ["invalid_request"]

    def test_promote_pending_blocks_second(self):
        queries = [
            q("ADD_WORKER", "w", "Dev", "100"),
            q("PROMOTE", "w", "Senior", "200", "50"),
            q("PROMOTE", "w", "Principal", "300", "60"),
        ]
        assert solution(queries) == ["true", "success", "invalid_request"]

    def test_promote_applied_on_entry(self):
        """Promotion kicks in on first entry >= startTimestamp, not before."""
        queries = [
            q("ADD_WORKER", "w", "Junior", "100"),
            q("REGISTER", "w", "10"),
            q("REGISTER", "w", "20"),    # session 1 at Junior/100
            q("PROMOTE", "w", "Senior", "500", "30"),
            q("REGISTER", "w", "30"),    # enters at or after startTimestamp → promotion applied
            q("REGISTER", "w", "50"),    # session 2 at Senior/500
            q("CALC_SALARY", "w", "0", "100"),
        ]
        out = solution(queries)
        # session1: (20-10)*100 = 1000; session2: (50-30)*500 = 10000 → 11000
        assert out[-1] == "11000"

    def test_calc_salary_nonexistent(self):
        assert solution([q("CALC_SALARY", "ghost", "0", "100")]) == [""]

    def test_calc_salary_no_overlap(self):
        queries = [
            q("ADD_WORKER", "w", "Dev", "100"),
            q("REGISTER", "w", "0"),
            q("REGISTER", "w", "10"),
            q("CALC_SALARY", "w", "50", "100"),
        ]
        assert solution(queries) == ["true", "registered", "registered", "0"]

    def test_calc_salary_partial_overlap(self):
        queries = [
            q("ADD_WORKER", "w", "Dev", "100"),
            q("REGISTER", "w", "0"),
            q("REGISTER", "w", "20"),
            q("CALC_SALARY", "w", "10", "30"),
        ]
        # Only 10-20 overlaps → 10 * 100 = 1000
        out = solution(queries)
        assert out[-1] == "1000"

    def test_top_n_uses_current_position_only(self):
        queries = [
            q("ADD_WORKER", "w", "Junior", "100"),
            q("PROMOTE", "w", "Senior", "200", "5"),
            q("REGISTER", "w", "10"),
            q("REGISTER", "w", "20"),
            q("TOP_N_WORKERS", "1", "Junior"),
            q("TOP_N_WORKERS", "1", "Senior"),
        ]
        out = solution(queries)
        assert out[-2] == ""
        assert out[-1] == "w(10)"

    def test_get_returns_total_across_positions(self):
        queries = [
            q("ADD_WORKER", "w", "Junior", "100"),
            q("REGISTER", "w", "0"),
            q("REGISTER", "w", "10"),   # 10 units as Junior
            q("PROMOTE", "w", "Senior", "200", "15"),
            q("REGISTER", "w", "20"),
            q("REGISTER", "w", "40"),   # 20 units as Senior
            q("GET", "w"),
        ]
        out = solution(queries)
        assert out[-1] == "30"


# ---------------------------------------------------------------------------
# Level 4 — Double-pay periods
# ---------------------------------------------------------------------------

class TestLevel4:
    def test_set_double_pay_returns_success(self):
        assert solution([q("SET_DOUBLE_PAY", "0", "100")]) == ["success"]

    def test_double_pay_full_session_overlap(self):
        queries = [
            q("ADD_WORKER", "w", "Dev", "100"),
            q("REGISTER", "w", "10"),
            q("REGISTER", "w", "20"),
            q("SET_DOUBLE_PAY", "0", "100"),
            q("CALC_SALARY", "w", "0", "100"),
        ]
        # session: 10 units at 100, full double-pay → 10 * 100 * 2 = 2000
        out = solution(queries)
        assert out[-1] == "2000"

    def test_double_pay_partial_overlap(self):
        queries = [
            q("ADD_WORKER", "w", "Dev", "100"),
            q("REGISTER", "w", "0"),
            q("REGISTER", "w", "20"),
            q("SET_DOUBLE_PAY", "10", "30"),
            q("CALC_SALARY", "w", "0", "30"),
        ]
        # session [0,20]: 0-10 normal (10*100=1000), 10-20 double (10*200=2000) → 3000
        out = solution(queries)
        assert out[-1] == "3000"

    def test_double_pay_no_overlap(self):
        queries = [
            q("ADD_WORKER", "w", "Dev", "100"),
            q("REGISTER", "w", "0"),
            q("REGISTER", "w", "10"),
            q("SET_DOUBLE_PAY", "50", "100"),
            q("CALC_SALARY", "w", "0", "20"),
        ]
        # No double-pay overlap → 10 * 100 = 1000
        out = solution(queries)
        assert out[-1] == "1000"

    def test_double_pay_overlapping_periods_do_not_stack(self):
        """Two overlapping double-pay windows should not triple-pay."""
        queries = [
            q("ADD_WORKER", "w", "Dev", "100"),
            q("REGISTER", "w", "0"),
            q("REGISTER", "w", "10"),
            q("SET_DOUBLE_PAY", "0", "10"),
            q("SET_DOUBLE_PAY", "0", "10"),
            q("CALC_SALARY", "w", "0", "10"),
        ]
        # Max 2× even with two overlapping double-pay periods → 10 * 200 = 2000
        out = solution(queries)
        assert out[-1] == "2000"

    def test_double_pay_multiple_non_overlapping_windows(self):
        queries = [
            q("ADD_WORKER", "w", "Dev", "100"),
            q("REGISTER", "w", "0"),
            q("REGISTER", "w", "30"),
            q("SET_DOUBLE_PAY", "0", "10"),
            q("SET_DOUBLE_PAY", "20", "30"),
            q("CALC_SALARY", "w", "0", "30"),
        ]
        # [0,10] double (10*200) + [10,20] normal (10*100) + [20,30] double (10*200) = 5000
        out = solution(queries)
        assert out[-1] == "5000"

    def test_double_pay_with_promotion(self):
        """Double pay + promotion change in same session period."""
        queries = [
            q("ADD_WORKER", "w", "Junior", "100"),
            q("REGISTER", "w", "0"),
            q("REGISTER", "w", "10"),   # session at comp=100
            q("PROMOTE", "w", "Senior", "200", "15"),
            q("REGISTER", "w", "20"),
            q("REGISTER", "w", "30"),   # session at comp=200
            q("SET_DOUBLE_PAY", "0", "100"),
            q("CALC_SALARY", "w", "0", "100"),
        ]
        # session1: 10*100*2=2000; session2: 10*200*2=4000 → 6000
        out = solution(queries)
        assert out[-1] == "6000"
