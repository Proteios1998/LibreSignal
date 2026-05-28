"""
Cloud Storage System — Test Suite
Run with:
    pytest test_storage.py -v
    pytest test_storage.py::TestLevel1 -v
    ...

Swap the import to simulation_solution to verify the reference solution.
"""
import pytest
from simulation import solution   # change to simulation_solution to check answers


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def run(queries):
    """Convert list-of-lists to solution output."""
    return solution([q.split() if isinstance(q, str) else q for q in queries])


def q(*args):
    return list(args)


# ---------------------------------------------------------------------------
# Level 1 — Basic file operations
# ---------------------------------------------------------------------------

class TestLevel1:
    def test_spec_example(self):
        queries = [
            q("ADD_FILE", "/dir1/dir2/file.txt", "10"),
            q("ADD_FILE", "/dir1/dir2/file.txt", "5"),
            q("GET_FILE_SIZE", "/dir1/dir2/file.txt"),
            q("DELETE_FILE", "/not-existing.file"),
            q("DELETE_FILE", "/dir1/dir2/file.txt"),
            q("GET_FILE_SIZE", "/not-existing.file"),
        ]
        assert solution(queries) == ["true", "false", "10", "", "10", ""]

    def test_add_file_success(self):
        assert solution([q("ADD_FILE", "/a.txt", "100")]) == ["true"]

    def test_add_file_duplicate(self):
        queries = [q("ADD_FILE", "/a.txt", "5"), q("ADD_FILE", "/a.txt", "5")]
        assert solution(queries) == ["true", "false"]

    def test_get_file_size_exists(self):
        queries = [q("ADD_FILE", "/f", "42"), q("GET_FILE_SIZE", "/f")]
        assert solution(queries) == ["true", "42"]

    def test_get_file_size_missing(self):
        assert solution([q("GET_FILE_SIZE", "/nope")]) == [""]

    def test_delete_file_exists(self):
        queries = [q("ADD_FILE", "/x", "7"), q("DELETE_FILE", "/x")]
        assert solution(queries) == ["true", "7"]

    def test_delete_file_missing(self):
        assert solution([q("DELETE_FILE", "/nope")]) == [""]

    def test_delete_then_readd(self):
        queries = [
            q("ADD_FILE", "/f", "10"),
            q("DELETE_FILE", "/f"),
            q("ADD_FILE", "/f", "20"),
            q("GET_FILE_SIZE", "/f"),
        ]
        assert solution(queries) == ["true", "10", "true", "20"]

    def test_get_after_delete(self):
        queries = [q("ADD_FILE", "/f", "5"), q("DELETE_FILE", "/f"), q("GET_FILE_SIZE", "/f")]
        assert solution(queries) == ["true", "5", ""]

    def test_multiple_files_independent(self):
        queries = [
            q("ADD_FILE", "/a", "1"),
            q("ADD_FILE", "/b", "2"),
            q("GET_FILE_SIZE", "/a"),
            q("GET_FILE_SIZE", "/b"),
            q("DELETE_FILE", "/a"),
            q("GET_FILE_SIZE", "/a"),
            q("GET_FILE_SIZE", "/b"),
        ]
        assert solution(queries) == ["true", "true", "1", "2", "1", "", "2"]


# ---------------------------------------------------------------------------
# Level 2 — Prefix statistics
# ---------------------------------------------------------------------------

class TestLevel2:
    def test_spec_example(self):
        queries = [
            q("ADD_FILE", "/dir/file1.txt", "5"),
            q("ADD_FILE", "/dir/file2", "20"),
            q("ADD_FILE", "/dir/deeper/file3.mov", "9"),
            q("GET_N_LARGEST", "/dir", "2"),
            q("GET_N_LARGEST", "/dir/file", "3"),
            q("GET_N_LARGEST", "/another_dir", "1"),
            q("ADD_FILE", "/big_file.mp4", "20"),
            q("GET_N_LARGEST", "/", "2"),
        ]
        assert solution(queries) == [
            "true", "true", "true",
            "/dir/file2(20), /dir/deeper/file3.mov(9)",
            "/dir/file2(20), /dir/file1.txt(5)",
            "",
            "true",
            "/big_file.mp4(20), /dir/file2(20)",
        ]

    def test_n_larger_than_matches(self):
        queries = [
            q("ADD_FILE", "/x/a", "3"),
            q("GET_N_LARGEST", "/x", "10"),
        ]
        assert solution(queries) == ["true", "/x/a(3)"]

    def test_no_prefix_match(self):
        queries = [
            q("ADD_FILE", "/z/file", "5"),
            q("GET_N_LARGEST", "/a", "1"),
        ]
        assert solution(queries) == ["true", ""]

    def test_tie_broken_lexicographically(self):
        queries = [
            q("ADD_FILE", "/z/b", "10"),
            q("ADD_FILE", "/z/a", "10"),
            q("GET_N_LARGEST", "/z", "2"),
        ]
        assert solution(queries) == ["true", "true", "/z/a(10), /z/b(10)"]

    def test_deleted_file_not_in_results(self):
        queries = [
            q("ADD_FILE", "/d/big", "100"),
            q("ADD_FILE", "/d/small", "1"),
            q("DELETE_FILE", "/d/big"),
            q("GET_N_LARGEST", "/d", "2"),
        ]
        assert solution(queries) == ["true", "true", "100", "/d/small(1)"]

    def test_prefix_root_slash(self):
        queries = [
            q("ADD_FILE", "/a", "5"),
            q("ADD_FILE", "/b", "10"),
            q("GET_N_LARGEST", "/", "1"),
        ]
        assert solution(queries) == ["true", "true", "/b(10)"]


# ---------------------------------------------------------------------------
# Level 3 — Multi-user support
# ---------------------------------------------------------------------------

class TestLevel3:
    def test_spec_example(self):
        queries = [
            q("ADD_USER", "user1", "200"),
            q("ADD_USER", "user1", "100"),
            q("ADD_FILE_BY", "user1", "/dir/file.med", "50"),
            q("ADD_FILE_BY", "user1", "/big.blob", "140"),
            q("ADD_FILE_BY", "user1", "/file-small", "20"),
            q("ADD_FILE", "/dir/admin_file", "300"),
            q("ADD_USER", "user2", "110"),
            q("ADD_FILE_BY", "user2", "/dir/file.med", "45"),
            q("ADD_FILE_BY", "user2", "/new_file", "50"),
            q("MERGE_USER", "user1", "user2"),
        ]
        assert solution(queries) == [
            "true", "false", "150", "10", "",
            "true", "true", "", "60", "70",
        ]

    def test_add_user_duplicate(self):
        queries = [q("ADD_USER", "u", "100"), q("ADD_USER", "u", "200")]
        assert solution(queries) == ["true", "false"]

    def test_add_file_by_capacity_exceeded(self):
        queries = [
            q("ADD_USER", "u", "10"),
            q("ADD_FILE_BY", "u", "/f", "11"),
        ]
        assert solution(queries) == ["true", ""]

    def test_add_file_by_already_exists(self):
        queries = [
            q("ADD_USER", "u1", "200"),
            q("ADD_USER", "u2", "200"),
            q("ADD_FILE_BY", "u1", "/shared", "10"),
            q("ADD_FILE_BY", "u2", "/shared", "10"),
        ]
        assert solution(queries) == ["true", "true", "190", ""]

    def test_merge_nonexistent_user(self):
        queries = [q("ADD_USER", "u1", "100"), q("MERGE_USER", "u1", "ghost")]
        assert solution(queries) == ["true", ""]

    def test_merge_same_user(self):
        queries = [q("ADD_USER", "u", "100"), q("MERGE_USER", "u", "u")]
        assert solution(queries) == ["true", ""]

    def test_merge_transfers_capacity(self):
        queries = [
            q("ADD_USER", "u1", "100"),
            q("ADD_USER", "u2", "80"),
            q("ADD_FILE_BY", "u2", "/f", "20"),
            q("MERGE_USER", "u1", "u2"),
        ]
        # u2 remaining = 60, u1 remaining starts at 100, after merge = 100 + 60 = 160
        assert solution(queries) == ["true", "true", "60", "160"]

    def test_merge_deletes_u2(self):
        queries = [
            q("ADD_USER", "u1", "100"),
            q("ADD_USER", "u2", "100"),
            q("MERGE_USER", "u1", "u2"),
            q("MERGE_USER", "u1", "u2"),  # u2 no longer exists
        ]
        assert solution(queries) == ["true", "true", "200", ""]

    def test_admin_files_unlimited(self):
        queries = [
            q("ADD_FILE", "/big", "99999"),
            q("GET_FILE_SIZE", "/big"),
        ]
        assert solution(queries) == ["true", "99999"]

    def test_delete_frees_user_capacity(self):
        queries = [
            q("ADD_USER", "u", "100"),
            q("ADD_FILE_BY", "u", "/f", "80"),
            q("DELETE_FILE", "/f"),
            q("ADD_FILE_BY", "u", "/g", "90"),  # should now succeed
        ]
        assert solution(queries) == ["true", "20", "80", "10"]


# ---------------------------------------------------------------------------
# Level 4 — Backup & restore
# ---------------------------------------------------------------------------

class TestLevel4:
    def test_spec_example(self):
        queries = [
            q("ADD_USER", "user", "100"),
            q("ADD_FILE_BY", "user", "/dir/file1", "50"),
            q("ADD_FILE_BY", "user", "/file2.txt", "30"),
            q("RESTORE_USER", "user"),          # no backup → delete all files
            q("ADD_FILE_BY", "user", "/file3.mp4", "60"),
            q("ADD_FILE_BY", "user", "/file4.txt", "10"),
            q("BACKUP_USER", "user"),
            q("DELETE_FILE", "/file3.mp4"),
            q("DELETE_FILE", "/file4.txt"),
            q("ADD_FILE_BY", "user", "/dir/file5.new", "20"),
            q("RESTORE_USER", "user"),          # restores /file4.txt, drops /dir/file5.new
        ]
        assert solution(queries) == [
            "true", "50", "20", "0",
            "40", "30", "2",
            "60", "10",
            "80", "1",
        ]

    def test_backup_nonexistent_user(self):
        assert solution([q("BACKUP_USER", "ghost")]) == [""]

    def test_restore_nonexistent_user(self):
        assert solution([q("RESTORE_USER", "ghost")]) == [""]

    def test_restore_no_backup_deletes_files(self):
        queries = [
            q("ADD_USER", "u", "200"),
            q("ADD_FILE_BY", "u", "/f1", "10"),
            q("ADD_FILE_BY", "u", "/f2", "10"),
            q("RESTORE_USER", "u"),
            q("GET_FILE_SIZE", "/f1"),
        ]
        assert solution(queries) == ["true", "190", "180", "0", ""]

    def test_backup_overwrite(self):
        queries = [
            q("ADD_USER", "u", "200"),
            q("ADD_FILE_BY", "u", "/f1", "10"),
            q("BACKUP_USER", "u"),
            q("ADD_FILE_BY", "u", "/f2", "20"),
            q("BACKUP_USER", "u"),      # overwrites — now 2 files backed up
            q("DELETE_FILE", "/f1"),
            q("DELETE_FILE", "/f2"),
            q("RESTORE_USER", "u"),     # should restore both f1 and f2
        ]
        assert solution(queries) == ["true", "190", "1", "170", "2", "10", "20", "2"]

    def test_restore_skips_conflicting_name(self):
        queries = [
            q("ADD_USER", "u1", "200"),
            q("ADD_USER", "u2", "200"),
            q("ADD_FILE_BY", "u1", "/shared", "10"),
            q("BACKUP_USER", "u1"),
            q("DELETE_FILE", "/shared"),
            q("ADD_FILE_BY", "u2", "/shared", "5"),  # u2 takes the name
            q("RESTORE_USER", "u1"),                  # /shared is taken → 0 restored
        ]
        assert solution(queries) == ["true", "true", "190", "1", "10", "195", "0"]

    def test_merge_deletes_backup(self):
        """After MERGE_USER, userId2's backup should be gone."""
        queries = [
            q("ADD_USER", "u1", "200"),
            q("ADD_USER", "u2", "200"),
            q("ADD_FILE_BY", "u2", "/f", "10"),
            q("BACKUP_USER", "u2"),
            q("MERGE_USER", "u1", "u2"),
            # u2 no longer exists — RESTORE should return ""
            q("RESTORE_USER", "u2"),
        ]
        assert solution(queries) == ["true", "true", "190", "1", "390", ""]

    def test_restore_does_not_change_capacity(self):
        queries = [
            q("ADD_USER", "u", "100"),
            q("ADD_FILE_BY", "u", "/f", "60"),
            q("BACKUP_USER", "u"),
            q("DELETE_FILE", "/f"),
            q("ADD_FILE_BY", "u", "/g", "90"),  # uses 90 of 100 capacity
            q("RESTORE_USER", "u"),              # restores /f (60), deletes /g
        ]
        # After restore: used = 60, remaining = 40
        assert solution(queries) == ["true", "40", "1", "60", "10", "1"]
