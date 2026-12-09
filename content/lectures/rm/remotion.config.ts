import { Config } from "@remotion/cli/config";
Config.setVideoImageFormat("jpeg");
Config.setOverwriteOutput(true);
const browser = process.env.REMOTION_BROWSER_EXECUTABLE;
if (browser) { Config.setBrowserExecutable(browser); Config.setChromiumOpenGlRenderer("swangle"); }
Config.setConcurrency(Number(process.env.REMOTION_CONCURRENCY ?? 4));
