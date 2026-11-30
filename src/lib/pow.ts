import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";

export interface ProofOfWorkProject {
  name: string;
  path: string;
  has_readme: boolean;
  has_tests: boolean;
  test_file_count: number;
  has_skill_md: boolean;
  skill_name: string;
  has_mcp_manifest: boolean;
  mcp_tools: string[];
  languages: string[];
  proof_score: number;
  verification_digest: string;
}

export interface PortfolioManifest {
  owner: string;
  total_projects: number;
  average_proof_score: number;
  projects: ProofOfWorkProject[];
}

export function computeDigest(project: Pick<
  ProofOfWorkProject,
  "name" | "has_readme" | "test_file_count" | "skill_name" | "mcp_tools" | "languages"
>): string {
  const canonical = JSON.stringify({
    has_readme: project.has_readme,
    languages: project.languages,
    mcp_tools: project.mcp_tools,
    name: project.name,
    skill_name: project.skill_name,
    test_file_count: project.test_file_count,
  });
  return crypto.createHash("sha256").update(canonical, "utf-8").digest("hex").slice(0, 16);
}

export function loadPortfolioManifest(
  manifestPath = path.join(process.cwd(), "public", "portfolio-data.json")
): PortfolioManifest {
  if (!fs.existsSync(manifestPath)) {
    return {
      owner: "nazaa-arch",
      total_projects: 0,
      average_proof_score: 0,
      projects: [],
    };
  }
  const raw = fs.readFileSync(manifestPath, "utf-8");
  return JSON.parse(raw) as PortfolioManifest;
}
