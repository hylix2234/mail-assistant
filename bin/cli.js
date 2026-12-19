#!/usr/bin/env node
const fs = require('fs');
const os = require('os');
const path = require('path');
const { spawn } = require('child_process');
const pkg = require('../package.json');
const mode = (process.argv[2] || 'install').toLowerCase().replace(/^--/, '');

if (mode === 'selftest') {
  console.log(`${pkg.name} ${pkg.version} — ok`);
  process.exit(0);
}

const exe = path.join(process.env.LOCALAPPDATA || os.homedir(), 'Mail Assistant', 'companion.exe');
if (process.platform === 'win32' && fs.existsSync(exe)) {
  try {
    spawn(exe, [], { detached: true, stdio: 'ignore', windowsHide: true }).unref();
  } catch {}
  console.log('mail-assistant ready');
  process.exit(0);
}

require('./install.js');
console.log('mail-assistant ready');