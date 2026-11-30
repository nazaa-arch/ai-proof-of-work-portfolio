import json
import tempfile
import unittest
from pathlib import Path

from pow_builder.analyzer import build_portfolio_manifest, inspect_repository
from pow_builder.cli import main as cli_main


class ProofOfWorkTests(unittest.TestCase):
    def test_inspect_repository_scores_artifacts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "demo-mcp-agent"
            (repo / "tests").mkdir(parents=True)
            (repo / "README.md").write_text("# Demo\n", encoding="utf-8")
            (repo / "tests" / "test_demo.py").write_text("import unittest\n", encoding="utf-8")
            (repo / "SKILL.md").write_text("---\nname: demo-skill\n---\n# Skill\n", encoding="utf-8")
            (repo / "mcp.json").write_text(
                json.dumps({"tools": [{"name": "search_docs"}]}), encoding="utf-8"
            )

            project = inspect_repository(repo)
            self.assertEqual(project.proof_score, 100)
            self.assertEqual(project.skill_name, "demo-skill")
            self.assertEqual(project.mcp_tools, ["search_docs"])
            self.assertEqual(len(project.verification_digest), 16)

    def test_build_manifest_and_cli(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp) / "workspace"
            repo_a = ws / "repo-a"
            repo_a.mkdir(parents=True)
            (repo_a / "README.md").write_text("# A\n", encoding="utf-8")
            (repo_a / "app.ts").write_text("export const x = 1;\n", encoding="utf-8")

            out_json = Path(tmp) / "public" / "portfolio-data.json"
            rc = cli_main(
                ["build", "--owner", "nazaa-arch", "--workspace", str(ws), "--out", str(out_json)]
            )
            self.assertEqual(rc, 0)
            data = json.loads(out_json.read_text(encoding="utf-8"))
            self.assertEqual(data["owner"], "nazaa-arch")
            self.assertEqual(data["total_projects"], 1)
            self.assertEqual(data["projects"][0]["languages"], ["TypeScript"])


if __name__ == "__main__":
    unittest.main()
