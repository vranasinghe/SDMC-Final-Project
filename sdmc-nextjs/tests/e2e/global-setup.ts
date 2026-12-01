import { spawn } from 'node:child_process';
import https from 'node:https';
import path from 'node:path';

// Starts the test server for the e2e suite and returns the teardown: the static export in out/
// (decision D-1, the only build since M10) behind the local static-host emulator
// (scripts/serve-export.ts), which applies out/_headers and out/_redirects with Cloudflare Pages'
// semantics. Served over HTTPS with a throwaway test certificate, as production is HTTPS-only
// (finding F-M9-2: WebKit applies the CSP's upgrade-insecure-requests to 127.0.0.1).
//
// Playwright's `webServer` option runs its command through a shell. On Windows it then stops
// only the `cmd.exe` wrapper, the server process keeps the port, and teardown waits until the
// global timeout (measured in M1: 150 s). Spawning node directly, without a shell, lets us stop
// exactly the process that owns the port.
export const PORT = 3100;
export const ORIGIN = `https://127.0.0.1:${PORT}`;
const URL = `${ORIGIN}/`;

export default async function globalSetup(): Promise<() => Promise<void>> {
  if (await isUp()) throw new Error(`${URL} is already in use — stop the process on port ${PORT} first.`);
  const server = spawn(process.execPath, [path.join(process.cwd(), 'scripts', 'serve-export.ts'), `--port=${PORT}`, '--https'], {
    cwd: process.cwd(),
    env: process.env,
    stdio: ['ignore', 'ignore', 'inherit'],
    shell: false,
  });

  const deadline = Date.now() + 60_000;
  while (!(await isUp())) {
    if (server.exitCode !== null) throw new Error(`the test server exited with code ${server.exitCode} (run \`npm run build\` first)`);
    if (Date.now() > deadline) { server.kill(); throw new Error(`the test server did not answer on ${URL} within 60 s`); }
    await new Promise((r) => setTimeout(r, 250));
  }

  return async () => {
    if (server.exitCode !== null) return;
    const exited = new Promise((r) => server.once('exit', r));
    server.kill();
    await Promise.race([exited, new Promise((r) => setTimeout(r, 5_000))]);
  };
}

/** Any HTTP answer counts; the throwaway test certificate is accepted (test server only). */
function isUp(): Promise<boolean> {
  return new Promise((resolve) => {
    const req = https.get(URL, { rejectUnauthorized: false, timeout: 1_000 }, (res) => { res.resume(); resolve(true); });
    req.on('timeout', () => { req.destroy(); resolve(false); });
    req.on('error', () => resolve(false));
  });
}
