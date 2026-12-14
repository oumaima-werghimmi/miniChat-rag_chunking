import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "MiniChat Gemini",
  description: "Chat en streaming avec Gemini",
};

export default function RootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="fr" className="h-full antialiased" suppressHydrationWarning>
      <body className="min-h-full flex flex-col font-sans">{children}</body>
    </html>
  );
}
