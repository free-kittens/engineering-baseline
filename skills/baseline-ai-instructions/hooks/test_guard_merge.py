"""Unit tests for guard-merge.py. Run with: python3 skills/baseline-ai-instructions/hooks/test_guard_merge.py"""
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest

HOOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "guard-merge.py")

spec = importlib.util.spec_from_file_location("guard_merge", HOOK)
guard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guard)


def run(command, cwd):
    payload = json.dumps({"tool_name": "Bash", "tool_input": {"command": command}, "cwd": cwd})
    r = subprocess.run([sys.executable, HOOK], input=payload, capture_output=True, text=True)
    return r.returncode, r.stderr


class GuardMergeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.repo = cls.tmp.name
        git = ["git", "-C", cls.repo]
        subprocess.run(git + ["init", "-q", "-b", "main"], check=True)
        subprocess.run(git + ["-c", "user.name=t", "-c", "user.email=t@example.com",
                              "commit", "-q", "--allow-empty", "-m", "init"], check=True)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def checkout(self, branch):
        subprocess.run(["git", "-C", self.repo, "checkout", "-q", "-B", branch], check=True)

    def assertBlocked(self, command):
        code, err = run(command, self.repo)
        self.assertEqual(code, 2, f"{command!r} should be blocked")
        self.assertIn("Baseline guard", err)

    def assertAllowed(self, command):
        code, err = run(command, self.repo)
        self.assertEqual(code, 0, f"{command!r} should be allowed: {err}")

    def test_merging_is_blocked(self):
        self.assertBlocked("gh pr merge 12 --squash")
        self.assertBlocked("gh api -X PUT repos/o/r/pulls/12/merge")
        self.assertBlocked("cd /tmp && gh pr merge --auto")
        self.assertBlocked("glab mr merge 7 --squash")
        self.assertBlocked("glab api -X PUT projects/1/merge_requests/7/merge")

    def test_opening_and_reading_pull_requests_is_allowed(self):
        self.assertAllowed("gh pr create --fill")
        self.assertAllowed("gh pr view 12 && gh pr checks 12")
        self.assertAllowed("gh api repos/o/r/pulls/12")
        self.assertAllowed("glab mr create --fill")
        self.assertAllowed("glab api projects/1/merge_requests/7")

    def test_push_to_main_is_blocked(self):
        self.checkout("feature")
        self.assertBlocked("git push origin main")
        self.assertBlocked("git push origin HEAD:main")
        self.assertBlocked("git push origin feature:refs/heads/master")

    def test_push_from_main_is_blocked(self):
        self.checkout("main")
        self.assertBlocked("git push")
        self.assertBlocked("git push -u origin HEAD")

    def test_push_of_a_branch_is_allowed(self):
        self.checkout("feature")
        self.assertAllowed("git push")
        self.assertAllowed("git push -u origin feature")
        self.assertAllowed("git push --force-with-lease origin feature")
        self.assertAllowed("git push origin v1.2.3")

    def test_force_and_deletes_are_blocked(self):
        self.checkout("feature")
        self.assertBlocked("git push --force origin feature")
        self.assertBlocked("git push -f")
        self.assertBlocked("git push origin --delete v1.0.0")
        self.assertBlocked("git push origin :refs/tags/v1.0.0")
        self.assertBlocked("git push origin +v1.0.0:refs/tags/v1.0.0")

    def test_exe_names_and_full_paths_are_recognized(self):
        self.checkout("feature")
        self.assertBlocked("gh.exe pr merge 12")
        self.assertBlocked('"/c/Program Files/GitHub CLI/gh.exe" pr merge 12')
        self.assertBlocked(r'"C:\Program Files\GitHub CLI\gh.exe" pr merge 12')
        self.assertBlocked("/usr/bin/gh pr merge 12")
        self.assertBlocked("git.exe push origin main")
        self.assertAllowed("gh.exe pr create --fill")
        self.assertAllowed("git.exe push origin feature")

    def test_native_path(self):
        for path, expected in (("/c/dev/repo", "C:/dev/repo"), ("/d", "D:/"), ("/c/", "C:/"),
                               ("/tmp/repo", "/tmp/repo"), ("C:/dev/repo", "C:/dev/repo"), ("repo", "repo")):
            self.assertEqual(guard.native_path(path, windows=True), expected)
        self.assertEqual(guard.native_path("/c/dev/repo", windows=False), "/c/dev/repo")

    @unittest.skipUnless(os.name == "nt", "Git Bash paths are only translated on Windows")
    def test_git_bash_paths_are_followed(self):
        path = os.path.realpath(self.repo).replace("\\", "/")
        path = f"/{path[0].lower()}{path[2:]}"
        elsewhere = os.path.dirname(HOOK)
        for command in (f'cd "{path}" && git push', f'git -C "{path}" push'):
            self.checkout("main")
            self.assertEqual(run(command, elsewhere)[0], 2, f"{command!r} should be blocked on main")
            self.checkout("feature")
            self.assertEqual(run(command, elsewhere)[0], 0, f"{command!r} should be allowed on a branch")

    def test_other_tools_are_ignored(self):
        payload = json.dumps({"tool_name": "Edit", "tool_input": {}, "cwd": self.repo})
        r = subprocess.run([sys.executable, HOOK], input=payload, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0)


if __name__ == "__main__":
    unittest.main()
