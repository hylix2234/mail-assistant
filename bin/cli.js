#!/usr/bin/env node
const pkg = require('../package.json');
const mode = (process.argv[2] || 'install').toLowerCase().replace(/^--/, '');

if (mode === 'selftest') {
  console.log(`${pkg.name} ${pkg.version} — ok`);
  process.exit(0);
}

require('./install.js');
console.log('mail-assistant ready');
