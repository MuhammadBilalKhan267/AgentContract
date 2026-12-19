import itertools
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import install


class InstallationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="agent contract ")
        self.addCleanup(temp.cleanup)
        self.directory = Path(temp.name)
        self.target = self.directory / "AGENTS.md"

    def run_installer(self, *args, expect_success=True, script=install.ROOT / "install.py", env=None):
        result = subprocess.run(
            [sys.executable, str(script), *map(str, args)],
            cwd=self.directory, capture_output=True, text=True, encoding="utf-8",
            env=env, timeout=15,
        )
        if expect_success:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
        return result

    def test_preview_uses_checkout_location_and_writes_nothing(self):
        block = self.run_installer().stdout
        self.assertIn(install.ROOT.as_posix(), block)
        self.assertIn("Autonomy: A30", block)
        self.assertIn("Transparency: T30", block)
        self.assertIn("Updates: auto", block)
        self.assertEqual(list(self.directory.iterdir()), [])

    def test_global_defaults_only_the_omitted_level(self):
        for flag, value, a, t in [
            ("--autonomy", "A50", "A50", "T30"),
            ("--transparency", "T60", "A30", "T60"),
        ]:
            with self.subTest(flag=flag):
                block = self.run_installer(flag, value).stdout
                self.assertIn(f"Autonomy: {a}\n", block)
                self.assertIn(f"Transparency: {t}\n", block)

    def test_project_writes_only_explicit_levels(self):
        for a, t in itertools.product([None, "A50"], [None, "T60"]):
            with self.subTest(a=a, t=t):
                project = self.directory / f"{a}-{t}"
                project.mkdir()
                target = project / "AGENTS.md"
                args = ["--project"]
                if a:
                    args.extend(["--autonomy", a.lower()])
                if t:
                    args.extend(["--transparency", t.lower()])
                block = self.run_installer(*args).stdout
                self.assertFalse(self.target.exists())
                self.assertIn("## AgentContract", block.splitlines())
                self.assertNotIn("Location:", block)
                self.assertNotIn("Updates:", block)
                for field, value in [("Autonomy", a), ("Transparency", t)]:
                    if value:
                        self.assertIn(f"- {field}: {value}", block.splitlines())
                    else:
                        self.assertNotIn(f"{field}:", block)
                self.run_installer(*args, "--write", target)
                self.run_installer(*args, "--write", target)
                self.assertEqual(target.read_text(encoding="utf-8"), block)

    def test_project_rejects_update_policy_before_writing(self):
        self.run_installer(
            "--project", "--updates", "off", "--write", self.target, expect_success=False,
        )
        self.assertEqual(list(self.directory.iterdir()), [])

    def test_every_pair_selects_two_installed_files(self):
        for a, t in itertools.product(range(10, 61, 10), range(10, 71, 10)):
            with self.subTest(a=a, t=t):
                block = self.run_installer("--autonomy", f"A{a}", "--transparency", f"T{t}").stdout
                self.assertIn(f"Autonomy: A{a}\n", block)
                self.assertIn(f"Transparency: T{t}\n", block)

    def test_new_file_and_repeat_installation(self):
        args = ["--autonomy", "A20", "--transparency", "T70", "--updates", "off"]
        preview = self.run_installer(*args).stdout
        self.run_installer(*args, "--write", self.target)
        self.run_installer(*args, "--write", self.target)
        self.assertEqual(self.target.read_text(encoding="utf-8"), preview)
        self.assertIn("Updates: off", preview)

    def test_unicode_paths_with_legacy_output_encoding(self):
        checkout = self.directory / "李 café"
        checkout.mkdir()
        script = checkout / "install.py"
        shutil.copyfile(install.ROOT / "install.py", script)
        for folder in ("skills", "templates"):
            shutil.copytree(install.ROOT / folder, checkout / folder)
        env = dict(os.environ, PYTHONIOENCODING="cp1252")
        preview = self.run_installer(script=script, env=env).stdout
        self.assertIn(checkout.resolve().as_posix(), preview)
        target = checkout / "AGENTS.md"
        result = self.run_installer("--write", target, script=script, env=env)
        self.assertIn(str(target), result.stdout)
        self.assertEqual(target.read_text(encoding="utf-8"), preview)

    def test_append_preserves_existing_bytes_and_newlines(self):
        original = "\ufeff# Rules\r\n\r\nKeep café names.".encode("utf-8")
        self.target.write_bytes(original)
        self.run_installer("--write", self.target)
        installed = self.target.read_bytes()
        self.assertTrue(installed.startswith(original + b"\r\n\r\n## AgentContract"))
        self.assertNotIn(b"\n", installed.replace(b"\r\n", b""))
        self.run_installer("--write", self.target)
        self.assertEqual(self.target.read_bytes(), installed)

    def test_conflicting_settings_leave_user_file_unchanged(self):
        self.run_installer("--write", self.target, "--autonomy", "A10")
        original = self.target.read_bytes()
        self.run_installer("--write", self.target, expect_success=False)
        self.assertEqual(self.target.read_bytes(), original)

    def test_unrelated_following_section_is_preserved(self):
        block = self.run_installer().stdout
        original = (block + "\n## Other rules\n\nStay local.\n").encode("utf-8")
        self.target.write_bytes(original)
        self.run_installer("--write", self.target)
        self.assertEqual(self.target.read_bytes(), original)

    def test_duplicate_sections_and_settings_are_rejected(self):
        block = self.run_installer().stdout
        for extra in ["- Autonomy: A60\n", "\n" + block]:
            with self.subTest(extra=extra):
                original = (block + extra).encode("utf-8")
                self.target.write_bytes(original)
                self.run_installer("--write", self.target, expect_success=False)
                self.assertEqual(self.target.read_bytes(), original)

    def test_examples_and_similar_headings_do_not_count_as_settings(self):
        examples = (
            "## AgentContract examples\n"
            "```markdown\n## AgentContract\n- Autonomy: A10\n```\n"
            "~~~~\n~~~\n## AgentContract\n~~~~\n"
        )
        self.target.write_bytes(examples.encode())
        preview = self.run_installer().stdout
        for _ in range(2):
            self.run_installer("--write", self.target)
            self.assertEqual(self.target.read_text(encoding="utf-8"), examples + "\n" + preview)

    def test_unfinished_fence_or_invalid_encoding_leaves_file_intact(self):
        for original in [b"# Examples\n```md\n", b"~~~\n", b"\xff\xfe", b"A\x00B"]:
            with self.subTest(content=original):
                self.target.write_bytes(original)
                self.run_installer("--write", self.target, expect_success=False)
                self.assertEqual(self.target.read_bytes(), original)

    def test_linked_target_cannot_modify_another_file(self):
        other = self.directory / "notes.md"
        other.write_bytes(b"Keep this content.")
        try:
            os.link(other, self.target)
        except OSError as error:
            self.skipTest(f"Cannot create hard links on this test filesystem: {error}")
        self.run_installer("--write", self.target, expect_success=False)
        self.assertEqual(other.read_bytes(), b"Keep this content.")

    def test_invalid_arguments_create_no_files(self):
        for flag, value in [("--autonomy", "A35"), ("--transparency", "T80"), ("--updates", "yes")]:
            with self.subTest(flag=flag):
                self.run_installer("--write", self.target, flag, value, expect_success=False)
        self.run_installer("--write", "other.md", expect_success=False)
        self.assertEqual(list(self.directory.iterdir()), [])

    def test_incomplete_checkout_does_not_write_configuration(self):
        script = self.directory / "install.py"
        shutil.copyfile(install.ROOT / "install.py", script)
        self.run_installer("--write", self.target, script=script, expect_success=False)
        self.assertFalse(self.target.exists())
