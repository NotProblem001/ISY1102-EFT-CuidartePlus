import { defineConfig, devices } from "@playwright/test";

// Escritorio: Chrome, Firefox, Safari (WebKit) y Edge (NFR-COMPAT-1). Los casos API y UI corren solo en Chromium.
const solo = /(api|ui|accesibilidad)\.spec\.mjs/;
const compat = /compat\.spec\.mjs/;
export default defineConfig({
  testDir: "./tests",
  workers: 1,
  retries: 0,
  timeout: 60_000,
  expect: { timeout: 10_000 },
  outputDir: "../reports/playwright-artefactos",
  reporter: [["list"], ["./reporter.mjs"], ["html", { outputFolder: "../reports/playwright-html", open: "never" }]],
  use: { baseURL: process.env.WEB_URL || "http://localhost:3334", viewport: { width: 1366, height: 768 }, deviceScaleFactor: 2, locale: "es-CL", timezoneId: "America/Santiago", trace: "off" },
  projects: [
    { name: "principal", testMatch: solo, use: { browserName: "chromium" } },
    { name: "chrome", testMatch: compat, use: { browserName: "chromium", channel: "chrome" } },
    { name: "firefox", testMatch: compat, use: { browserName: "firefox" } },
    { name: "safari-webkit", testMatch: compat, use: { browserName: "webkit" } },
    { name: "edge", testMatch: compat, use: { browserName: "chromium", channel: "msedge" } },
    { name: "movil-android", testMatch: compat, use: { ...devices["Pixel 7"] } },
    { name: "tablet-ipad", testMatch: compat, use: { ...devices["iPad (gen 7)"] } },
  ],
});
