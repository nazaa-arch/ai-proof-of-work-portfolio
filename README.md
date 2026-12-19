# ai-proof-of-work-portfolio

[![CI](https://github.com/nazaa-arch/ai-proof-of-work-portfolio/actions/workflows/ci.yml/badge.svg)](https://github.com/nazaa-arch/ai-proof-of-work-portfolio/actions/workflows/ci.yml) ![Update](https://img.shields.io/badge/label-update%20%7C%202026--12--19-2ea44f) ![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)

Builder portofolio **Proof-of-Work terverifikasi** untuk developer AI (**TypeScript / Next.js + Python**) yang mengonversi repositori GitHub, definisi **MCP Server**, serta **Agent Skill (`SKILL.md`)** menjadi bukti keterampilan terukur lengkap dengan skor dan *digest* kriptografis SHA-256.

## Fitur Utama

- **Pemindai Artefak Nyata (`pow_builder`)**: Memverifikasi keberadaan `README.md`, file unit tests, `SKILL.md`, dan definisi tool MCP (`mcp.json` / `mcp_server.py`) lalu menghitung skor `0-100`.
- **Digest Verifikasi SHA-256**: Setiap kartu proyek memiliki `verification_digest` deterministik yang dapat diverifikasi ulang oleh endpoint API Next.js (`/api/verify`).
- **Frontend Next.js + TypeScript App Router**: Menampilkan daftar proyek, skor Proof-of-Work, bahasa pemrograman, Agent Skill, dan daftar MCP tools secara rapi.

## Instalasi

```bash
git clone https://github.com/nazaa-arch/ai-proof-of-work-portfolio.git
cd ai-proof-of-work-portfolio

# Opsional untuk menjalankan web Next.js:
npm install
```

## Contoh Penggunaan

```bash
# Bangun manifest portofolio dari folder workspace berisi beberapa repo
python -m pow_builder.cli build --owner nazaa-arch --workspace .. --out public/portfolio-data.json

# Jalankan web Next.js (setelah npm install)
npm run dev

# Jalankan unit tests
python -m unittest discover -s tests -v
```

## Lisensi

MIT License — lihat [LICENSE](LICENSE).
