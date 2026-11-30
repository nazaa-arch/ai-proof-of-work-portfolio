import { loadPortfolioManifest } from "@/lib/pow";

export default function PortfolioPage() {
  const manifest = loadPortfolioManifest();

  return (
    <main style={{ maxWidth: 960, margin: "0 auto", padding: "3rem 1.5rem" }}>
      <h1 style={{ fontSize: "2rem", marginBottom: "0.5rem" }}>
        AI Developer Proof-of-Work — @{manifest.owner}
      </h1>
      <p style={{ color: "#9ca3af", marginBottom: "2rem" }}>
        Total Proyek Terverifikasi: <strong>{manifest.total_projects}</strong> | Rata-rata Skor Proof:{" "}
        <strong>{manifest.average_proof_score}/100</strong>
      </p>

      <section style={{ display: "grid", gap: "1rem" }}>
        {manifest.projects.map((proj) => (
          <article
            key={proj.name}
            style={{
              border: "1px solid #1f2937",
              borderRadius: 12,
              padding: "1.25rem",
              background: "#111827",
            }}
          >
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
              <h2 style={{ margin: 0, fontSize: "1.25rem" }}>{proj.name}</h2>
              <span style={{ background: "#065f46", padding: "0.25rem 0.65rem", borderRadius: 999, fontSize: "0.85rem" }}>
                Score {proj.proof_score}/100
              </span>
            </div>
            <p style={{ color: "#9ca3af", fontSize: "0.9rem" }}>
              Bahasa: {proj.languages.join(", ") || "-"} | Unit Tests: {proj.test_file_count} | Digest:{" "}
              <code>{proj.verification_digest}</code>
            </p>
            {proj.has_skill_md && <p>Agent Skill: <code>{proj.skill_name}</code></p>}
            {proj.mcp_tools.length > 0 && (
              <p>MCP Tools: {proj.mcp_tools.map((t) => <code key={t} style={{ marginRight: 6 }}>{t}</code>)}</p>
            )}
          </article>
        ))}
      </section>
    </main>
  );
}
