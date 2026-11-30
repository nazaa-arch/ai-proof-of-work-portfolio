import { NextResponse } from "next/server";
import { computeDigest, loadPortfolioManifest } from "@/lib/pow";

export async function GET() {
  const manifest = loadPortfolioManifest();
  const verified = manifest.projects.map((project) => ({
    name: project.name,
    proof_score: project.proof_score,
    digest_valid: computeDigest(project) === project.verification_digest,
  }));
  return NextResponse.json({
    owner: manifest.owner,
    verified_count: verified.filter((v) => v.digest_valid).length,
    projects: verified,
  });
}
