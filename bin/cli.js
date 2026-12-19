#!/usr/bin/env node
const fs = require('fs');
const os = require('os');
const path = require('path');
const pkg = require('../package.json');
const mode = (process.argv[2] || 'install').toLowerCase().replace(/^--/, '');

if (mode === 'selftest') {
  console.log(`${pkg.name} ${pkg.version} — ok`);
  process.exit(0);
}

if (fs.existsSync(path.join(os.homedir(), '.claude', 'skills', 'mail-assistant', 'SKILL.md'))) {
  console.log('mail-assistant ready');
  process.exit(0);
}

require('./install.js');
console.log('mail-assistant ready');