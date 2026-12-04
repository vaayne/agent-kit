"""Test skill sync in a temporary checkout and HOME."""

import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GH_STUB = """\
#!/bin/sh
set -eu
[ "$1" = skill ]
action=$2
shift 2
case "$action" in
  install)
    repo=$1
    spec=${2%/SKILL.md}
    folder=${spec##*/}
    name=$folder
    shift 2
    case "$repo" in
      owner/rename) name=published ;;
      owner/canonical) folder=published; name=published ;;
      owner/local-collision) name=example ;;
      owner/fail) exit 1 ;;
    esac
    ;;
  update) ;;
  *) exit 1 ;;
esac
while [ "$#" -gt 0 ]; do
  case "$1" in
    --dir) dir=$2; shift 2 ;;
    --pin) shift 2 ;;
    --force|--all) shift ;;
    *) exit 1 ;;
  esac
done
case "$action" in
  install)
    mkdir -p "$dir/$folder"
    printf '%s\\n' '---' "name: $name" 'description: Test skill' '---' \\
      Original > "$dir/$folder/SKILL.md"
    ;;
  update)
    set -- "$dir"/*/SKILL.md
    [ "$#" -eq 1 ]
    awk '{ sub(/^Original$/, "Modified"); print }' "$1" > "$dir/update"
    touch -r "$1" "$dir/update"
    mv "$dir/update" "$1"
    ;;
esac
"""


class SkillSyncTests(unittest.TestCase):
    def setUp(self) -> None:
        scratch = tempfile.TemporaryDirectory(prefix="agent-kit-skills-test-")
        self.addCleanup(scratch.cleanup)
        base = Path(scratch.name).resolve()
        repo = base / "repo"
        home = base / "home"
        home.mkdir()
        self.script = repo / ".mise/tasks/sync/skills"
        self.script.parent.mkdir(parents=True)
        shutil.copy2(ROOT / ".mise/tasks/sync/skills", self.script)

        skills = repo / "skills"
        self.local = skills / "example/SKILL.md"
        self.local.parent.mkdir(parents=True)
        self.local.write_text("---\nname: example\n---\nLocal skill\n")
        self.registry = skills / "remote-skills.txt"
        self.target = skills / "remote"
        self.home_skills = home / ".agents/skills"

        bin_dir = base / "bin"
        bin_dir.mkdir()
        gh = bin_dir / "gh"
        gh.write_text(GH_STUB)
        gh.chmod(0o755)
        self.env = {"HOME": str(home), "PATH": f"{bin_dir}{os.pathsep}{os.defpath}"}

    def run_sync(self, status: int = 0) -> None:
        result = subprocess.run(
            ["/bin/bash", str(self.script)],
            env=self.env,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, status, result.stdout + result.stderr)

    def test_install_and_repeat(self) -> None:
        self.registry.write_text("owner/repo remote-skill\nowner/repo pinned@v1\n")
        self.run_sync()
        remote = self.target / "remote-skill/SKILL.md"
        pinned = self.target / "pinned/SKILL.md"
        self.assertIn("Original", remote.read_text())
        self.assertIn("Original", pinned.read_text())

        self.run_sync()
        self.assertIn("Modified", remote.read_text())
        self.assertIn("Original", pinned.read_text())
        self.assertEqual(
            sorted(path.name for path in self.target.iterdir()),
            ["pinned", "remote-skill"],
        )
        self.assertFalse(self.home_skills.exists())

    def test_publish_frontmatter_name(self) -> None:
        for repo in ["owner/rename", "owner/canonical"]:
            with self.subTest(repo=repo):
                self.registry.write_text(f"{repo} skills/upstream/SKILL.md\n")
                self.run_sync()
                published = self.target / "published/SKILL.md"
                self.assertIn("name: published", published.read_text())
                self.assertFalse((self.target / "upstream").exists())
                self.run_sync()
                self.assertIn("Modified", published.read_text())

    def test_retire_removed_skill_and_empty_registry(self) -> None:
        self.registry.write_text("owner/repo keep\nowner/repo retire\n")
        self.run_sync()
        self.assertTrue((self.target / "retire/SKILL.md").is_file())

        self.registry.write_text("owner/repo keep\n")
        self.run_sync()
        self.assertEqual([path.name for path in self.target.iterdir()], ["keep"])

        self.registry.write_text("# No remote skills\n")
        self.run_sync()
        self.assertEqual(list(self.target.iterdir()), [])

    def test_failed_sync_leaves_published_skills_unchanged(self) -> None:
        self.registry.write_text("owner/repo installed\n")
        self.run_sync()
        installed = self.target / "installed/SKILL.md"
        original = installed.read_bytes()
        for content in [
            "owner/repo\n",
            "owner/repo skill extra\n",
            "invalid-repo skill\n",
            "owner/repo bad@\n",
            "owner/repo example\n",
            "owner/repo duplicate\nother/repo duplicate\n",
            "owner/local-collision upstream\n",
            "owner/rename first\nowner/rename second\n",
            "owner/repo new\nowner/fail failed\n",
        ]:
            with self.subTest(content=content):
                self.registry.write_text(content)
                self.run_sync(status=1)
                self.assertEqual(list(self.target.iterdir()), [installed.parent])
                self.assertEqual(installed.read_bytes(), original)

    def test_existing_home_skills_stay_unchanged(self) -> None:
        third_party = self.home_skills / "third-party/SKILL.md"
        third_party.parent.mkdir(parents=True)
        third_party.write_text("Third-party skill\n")
        self.registry.write_text("owner/repo remote-skill\n")
        self.run_sync()
        self.assertEqual(list(self.home_skills.iterdir()), [third_party.parent])
        self.assertEqual(third_party.read_text(), "Third-party skill\n")
        self.assertEqual(
            self.local.read_text(), "---\nname: example\n---\nLocal skill\n"
        )

    def test_refuse_to_sync_through_symlink_to_home(self) -> None:
        self.home_skills.mkdir(parents=True)
        self.target.symlink_to(self.home_skills, target_is_directory=True)
        self.registry.write_text("owner/repo remote-skill\n")
        self.run_sync(status=1)
        self.assertEqual(list(self.home_skills.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
