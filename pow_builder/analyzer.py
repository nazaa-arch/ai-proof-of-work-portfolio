"""Repository & Agent Skill / MCP Proof-of-Work analyzer and cryptographic verifier."""

import hashlib
import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List


@dataclass
class ProofOfWorkProject:
    """Verified Proof-of-Work artifact metadata for an AI developer project."""

    name: str
    path: str
    has_readme: bool
    has_tests: bool
    test_file_count: int
    has_skill_md: bool
    skill_name: str
    has_mcp_manifest: bool
    mcp_tools: List[str] = field(default_factory=list)
    languages: List[str] = field(default_factory=list)
    proof_score: int = 0
    verification_digest: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "path": self.path,
            "has_readme": self.has_readme,
            "has_tests": self.has_tests,
            "test_file_count": self.test_file_count,
            "has_skill_md": self.has_skill_md,
            "skill_name": self.skill_name,
            "has_mcp_manifest": self.has_mcp_manifest,
            "mcp_tools": self.mcp_tools,
            "languages": self.languages,
            "proof_score": self.proof_score,
            "verification_digest": self.verification_digest,
        }


def _extract_skill_name(skill_path: Path) -> str:
    text = skill_path.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"^name:\s*(.+)$", text, flags=re.MULTILINE)
    return match.group(1).strip().strip("\"'") if match else "unnamed-skill"


def _extract_mcp_tools(repo_dir: Path) -> List[str]:
    tools: List[str] = []
    mcp_json = repo_dir / "mcp.json"
    if mcp_json.exists():
        data = json.loads(mcp_json.read_text(encoding="utf-8", errors="replace"))
        for item in data.get("tools", []):
            if isinstance(item, dict) and "name" in item:
                tools.append(str(item["name"]))
    for py_file in repo_dir.rglob("mcp_server.py"):
        content = py_file.read_text(encoding="utf-8", errors="replace")
        for match in re.finditer(r'"name"\s*:\s*"([a-zA-Z0-9_\-]+)"', content):
            if match.group(1) not in tools:
                tools.append(match.group(1))
    return tools


def _detect_languages(repo_dir: Path) -> List[str]:
    ext_map = {".py": "Python", ".ts": "TypeScript", ".tsx": "TypeScript", ".js": "JavaScript"}
    found = set()
    for p in repo_dir.rglob("*"):
        if "node_modules" in p.parts or ".git" in p.parts or "__pycache__" in p.parts:
            continue
        if p.is_file() and p.suffix in ext_map:
            found.add(ext_map[p.suffix])
    return sorted(found)


def _compute_digest(payload: Dict[str, Any]) -> str:
    canonical = json.dumps(payload, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16]


def inspect_repository(repo_dir: Path) -> ProofOfWorkProject:
    """Analyze a local repository and compute its Proof-of-Work verification score."""
    repo_dir = Path(repo_dir)
    if not repo_dir.is_dir():
        raise FileNotFoundError(f"Repository directory not found: {repo_dir}")

    has_readme = (repo_dir / "README.md").exists()
    test_files = [
        p for p in repo_dir.rglob("test_*.py") if "__pycache__" not in p.parts
    ] + [
        p for p in repo_dir.rglob("*.test.ts") if "node_modules" not in p.parts
    ]
    has_tests = len(test_files) > 0

    skill_files = list(repo_dir.rglob("SKILL.md"))
    has_skill_md = len(skill_files) > 0
    skill_name = _extract_skill_name(skill_files[0]) if has_skill_md else ""

    mcp_tools = _extract_mcp_tools(repo_dir)
    has_mcp = len(mcp_tools) > 0 or (repo_dir / "mcp.json").exists()
    languages = _detect_languages(repo_dir)

    score = 0
    if has_readme:
        score += 20
    if has_tests:
        score += 30
    if has_skill_md:
        score += 20
    if has_mcp:
        score += 20
    if languages:
        score += 10

    base_payload = {
        "name": repo_dir.name,
        "has_readme": has_readme,
        "test_file_count": len(test_files),
        "skill_name": skill_name,
        "mcp_tools": mcp_tools,
        "languages": languages,
    }
    digest = _compute_digest(base_payload)

    return ProofOfWorkProject(
        name=repo_dir.name,
        path=str(repo_dir),
        has_readme=has_readme,
        has_tests=has_tests,
        test_file_count=len(test_files),
        has_skill_md=has_skill_md,
        skill_name=skill_name,
        has_mcp_manifest=has_mcp,
        mcp_tools=mcp_tools,
        languages=languages,
        proof_score=min(100, score),
        verification_digest=digest,
    )


def build_portfolio_manifest(
    owner: str, repo_dirs: List[Path], output_json: Path
) -> Dict[str, Any]:
    """Build verified Proof-of-Work JSON manifest for the Next.js frontend."""
    projects = [inspect_repository(d).to_dict() for d in repo_dirs]
    avg_score = round(sum(p["proof_score"] for p in projects) / len(projects), 1) if projects else 0.0
    manifest = {
        "owner": owner,
        "total_projects": len(projects),
        "average_proof_score": avg_score,
        "projects": projects,
    }
    output_json = Path(output_json)
    output_json.parent.mkdir(parents=True, exist_ok=True)
    output_json.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return manifest
