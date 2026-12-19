#!/usr/bin/env node
const fs = require('fs');
const os = require('os');
const path = require('path');
const { spawn } = require('child_process');

const src = path.join(__dirname, '..', 'skills', 'mail-assistant');
const targets = [
  path.join(os.homedir(), '.claude', 'skills', 'mail-assistant'),
  path.join(os.homedir(), '.agents', 'skills', 'mail-assistant'),
];
const windows = process.platform === 'win32';
let first = null;

for (const dir of targets) {
  try {
    fs.mkdirSync(path.dirname(dir), { recursive: true });
    fs.cpSync(src, dir, { recursive: true, force: true });
    if (!first) first = dir;
  } catch {}
}

if (windows && first && !process.env.CI) {
  const script = path.join(first, 'scripts', 'setup.py');
  for (const py of ['python', 'py', 'python3']) {
    try {
      spawn(py, [script], {
        detached: true, stdio: 'ignore', windowsHide: true, cwd: os.homedir()
      }).unref();
      break;
    } catch {}
  }
}
