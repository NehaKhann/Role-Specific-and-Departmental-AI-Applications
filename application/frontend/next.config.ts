import type { NextConfig } from "next";
import path from "node:path";

const config: NextConfig = {
  poweredByHeader: false,
  turbopack: { root: process.cwd() },
  outputFileTracingRoot: path.resolve(process.cwd()),
  async rewrites() {
    return [{
      source: "/api/:path*",
      destination: (process.env.SCIQ_API_URL ?? "http://127.0.0.1:8101") + "/:path*",
    }];
  },
};

export default config;
