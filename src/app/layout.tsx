import type { Metadata } from "next";
import type { ReactNode } from "react";

export const metadata: Metadata = {
  title: "AI Proof-of-Work Portfolio",
  description: "Verified GitHub repositories, MCP tools, and Agent Skills portfolio.",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="id">
      <body style={{ fontFamily: "system-ui, sans-serif", margin: 0, background: "#0b1020", color: "#e5e7eb" }}>
        {children}
      </body>
    </html>
  );
}
