#!/usr/bin/env bun
/**
 * Unified 3-Layer Quality Gate Runner (FR-021)
 *
 * Verifies prerequisites (Playwright CLI & Python Pytest across macOS/Linux/Windows),
 * runs Layer 1 (Web UI) + Layer 2 (REST API Contracts & SLAs) + Layer 3 (AI Semantic Eval),
 * and propagates exact exit codes.
 */

import { existsSync } from 'node:fs';
import { join } from 'node:path';

const ROOT_DIR = join(import.meta.dir, '..');

export function resolvePytestCommand(rootDir: string = ROOT_DIR): string[] | null {
  const posixVenv = join(rootDir, '.venv', 'bin', 'pytest');
  if (existsSync(posixVenv)) {
    return [posixVenv];
  }

  const winVenv = join(rootDir, '.venv', 'Scripts', 'pytest.exe');
  if (existsSync(winVenv)) {
    return [winVenv];
  }

  const globalPytest = Bun.which('pytest');
  if (globalPytest) {
    return [globalPytest];
  }

  return null;
}

async function runStep(label: string, cmd: string[]): Promise<number> {
  console.log(`\n▶ ${label}`);
  const proc = Bun.spawn(cmd, {
    cwd: ROOT_DIR,
    stdio: ['inherit', 'inherit', 'inherit'],
    env: process.env,
  });
  const exitCode = await proc.exited;
  return exitCode;
}

async function main(): Promise<void> {
  const playwrightBin = join(ROOT_DIR, 'node_modules', '.bin', 'playwright');
  if (!existsSync(playwrightBin)) {
    console.error(
      '✗ Missing Playwright binary. Run `bun install && bun x playwright install` first.',
    );
    process.exit(1);
  }

  const pytestCmd = resolvePytestCommand(ROOT_DIR);
  if (!pytestCmd) {
    console.error(
      '✗ Missing Python Pytest environment. Bootstrap with:\n'
      + '  python3 -m venv .venv && .venv/bin/pip install -r requirements.txt',
    );
    process.exit(1);
  }

  const pwExit = await runStep(
    'Layer 1 (Web UI) & Layer 2 (API Contracts & SLAs) — Playwright',
    [playwrightBin, 'test'],
  );
  if (pwExit !== 0) {
    process.exit(pwExit);
  }

  const pyExit = await runStep(
    'Layer 3 (AI Semantic Evaluation & RAG Harness) — Pytest',
    [...pytestCmd, 'tests/ai_eval', '-v'],
  );
  if (pyExit !== 0) {
    process.exit(pyExit);
  }

  console.log('\n✓ All 3 Quality Gate layers passed!\n');
}

if (import.meta.main) {
  await main();
}
