/**
 * Note: When using the Node.JS APIs, the config file
 * doesn't apply. Instead, pass options directly to the APIs.
 *
 * All configuration options: https://remotion.dev/docs/config
 */

import { Config } from "@remotion/cli/config";
import { enableTailwind } from "@remotion/tailwind-v4";

Config.setRspack(true);
Config.setVideoImageFormat("jpeg");
Config.setOverwriteOutput(true);
Config.overrideBundlerConfig(enableTailwind);

// Sandboxes that cannot reach remotion.media to fetch Chrome Headless Shell can
// point at a local Chromium instead. Unset on a normal machine.
const browser = process.env.REMOTION_BROWSER_EXECUTABLE;
if (browser) {
  Config.setBrowserExecutable(browser);
  Config.setChromiumOpenGlRenderer("swangle");
}
Config.setConcurrency(Number(process.env.REMOTION_CONCURRENCY ?? 4));
