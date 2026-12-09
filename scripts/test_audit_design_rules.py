import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("audit-design-rules.py").resolve()


class AuditCommandTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory(prefix="design audit ")
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)

    def run_audit(self, target):
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPT), str(target)],
            cwd=self.root,
            capture_output=True,
            text=True,
        )

    def test_missing_target_is_an_error(self):
        result = self.run_audit(self.root / "missing")
        self.assertEqual(result.returncode, 2)
        self.assertNotIn("未检测到", result.stdout)

    def test_directory_without_supported_files_is_an_error(self):
        (self.root / "notes.md").write_text("No frontend source", encoding="utf-8")
        result = self.run_audit(self.root)
        self.assertEqual(result.returncode, 2)
        self.assertNotIn("未检测到", result.stdout)

    def test_unsupported_file_is_an_error(self):
        target = self.root / "notes.md"
        target.write_text("No frontend source", encoding="utf-8")
        result = self.run_audit(target)
        self.assertEqual(result.returncode, 2)
        self.assertNotIn("未检测到", result.stdout)

    def test_unreadable_subdirectory_does_not_pass_a_partial_scan(self):
        (self.root / "clean.tsx").write_text("<main />", encoding="utf-8")
        private = self.root / "private"
        private.mkdir()
        (private / "bad.tsx").write_text('<div className="border-black" />', encoding="utf-8")
        private.chmod(0)
        try:
            if os.access(private, os.R_OK | os.X_OK):
                self.skipTest("当前用户可绕过目录权限，无法复现不可读目录")
            result = self.run_audit(self.root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("private", result.stderr)
            self.assertNotIn("未检测到", result.stdout)
            self.assertNotIn("Traceback", result.stderr)
        finally:
            private.chmod(0o700)

    def test_clean_source_passes_from_another_working_directory(self):
        (self.root / "page.tsx").write_text("export default () => <main />;", encoding="utf-8")
        result = self.run_audit(self.root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("未检测到", result.stdout)

    def test_violation_returns_failure(self):
        target = self.root / "page.tsx"
        target.write_text('<div className="border-black" />', encoding="utf-8")
        result = self.run_audit(target)
        self.assertEqual(result.returncode, 1)
        self.assertIn("DS-001", result.stdout)

    def test_read_failure_is_reported_without_a_traceback(self):
        target = self.root / "invalid.tsx"
        target.write_bytes(b"\xff")
        result = self.run_audit(target)
        self.assertEqual(result.returncode, 1)
        self.assertIn("IO-ERR", result.stdout)
        self.assertNotIn("Traceback", result.stderr)

    def test_dirty_shadow_and_pure_black_dark_mode_are_flagged(self):
        target = self.root / "panel.tsx"
        target.write_text(
            '<div className="dark:bg-black" style={{ boxShadow: "0 0 20px rgba(0, 0, 0, 0.5)" }} />\n'
            '<div style="box-shadow: 0 0 16px rgba(0, 0, 0, 0.45);" />\n',
            encoding="utf-8",
        )
        result = self.run_audit(target)
        self.assertEqual(result.returncode, 1)
        self.assertIn("DS-010", result.stdout)
        self.assertIn("DS-011", result.stdout)

    def test_number_code_field_and_glass_card_are_flagged(self):
        target = self.root / "form.tsx"
        target.write_text(
            '<input type="number" autoComplete="one-time-code" />\n'
            '<div className="card backdrop-blur-md border-white/40" />\n'
            '<input type="text" inputMode="numeric" autoComplete="one-time-code" />\n',
            encoding="utf-8",
        )
        result = self.run_audit(target)
        self.assertEqual(result.returncode, 1)
        self.assertIn("DS-012", result.stdout)
        self.assertIn("DS-013", result.stdout)


if __name__ == "__main__":
    unittest.main()
