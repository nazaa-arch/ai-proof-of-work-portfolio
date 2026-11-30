"""CLI entry point for building verified AI Proof-of-Work portfolios."""

import argparse
import json
from pathlib import Path
from typing import List, Optional

from .analyzer import build_portfolio_manifest


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pow-builder",
        description="Bangun portofolio Proof-of-Work terverifikasi dari repo GitHub, MCP, dan Agent Skill.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    gen = sub.add_parser("build", help="Pindai direktori proyek dan hasilkan portfolio-data.json")
    gen.add_argument("--owner", required=True, help="Username GitHub / pemilik portofolio")
    gen.add_argument(
        "--workspace",
        type=Path,
        required=True,
        help="Folder induk berisi beberapa repositori proyek",
    )
    gen.add_argument(
        "--out",
        type=Path,
        default=Path("public/portfolio-data.json"),
        help="Path output JSON untuk aplikasi Next.js",
    )
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "build":
        repo_dirs = sorted(
            p for p in args.workspace.iterdir() if p.is_dir() and not p.name.startswith(".")
        )
        manifest = build_portfolio_manifest(args.owner, repo_dirs, args.out)
        print(json.dumps(manifest, indent=2, ensure_ascii=False))
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
