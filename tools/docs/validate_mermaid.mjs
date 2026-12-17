#!/usr/bin/env node
// Read-only Mermaid parser. No install, network, rendering or Git mutation.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';
import { spawnSync } from 'node:child_process';
const here = path.dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
let root = path.resolve(here, '../..');
let modules = path.join(here, 'node_modules');
let checkDependencies = false;
for (let i = 0; i < args.length; i++) {
  if (args[i] === '--check-dependencies') { checkDependencies = true; continue; }
  if (!['--root', '--node-modules'].includes(args[i]) || !args[i + 1]) {
    process.stderr.write('Usage: node validate_mermaid.mjs [--root PATH] [--node-modules PATH] [--check-dependencies]\n');
    process.exit(2);
  }
  const key = args[i++];
  if (key === '--root') root = path.resolve(args[i]);
  else modules = path.resolve(args[i]);
}
try {
  root = fs.realpathSync(root);
  if (![24, 26].includes(Number(process.versions.node.split('.')[0]))) {
    throw new Error('Use supported Node 24 or 26 for documentation validation');
  }
  const requireFromTools = createRequire(path.join(modules, '__resolver.cjs'));
  const { JSDOM } = await import(pathToFileURL(requireFromTools.resolve('jsdom')));
  const window = new JSDOM('').window;
  globalThis.window = window; globalThis.document = window.document;
  const { default: mermaid } = await import(pathToFileURL(requireFromTools.resolve('mermaid')));
  const version = JSON.parse(fs.readFileSync(path.join(modules, 'mermaid/package.json'), 'utf8')).version;
  const jsdomVersion = JSON.parse(fs.readFileSync(path.join(modules, 'jsdom/package.json'), 'utf8')).version;
  if (version !== '11.17.2' || jsdomVersion !== '27.4.0') {
    throw new Error(`Expected Mermaid 11.17.2 / jsdom 27.4.0; got ${version} / ${jsdomVersion}`);
  }
  if (checkDependencies) {
    process.stdout.write(`Dependencies ready: Mermaid ${version}, jsdom ${jsdomVersion}\n`);
    window.close();
    process.exit(0);
  }
  mermaid.initialize({ startOnLoad: false, securityLevel: 'strict' });
  const listing = spawnSync('git', ['-C', root, 'ls-files', '-z', '--cached', '--others', '--exclude-standard'], { encoding: 'utf8' });
  if (listing.error || listing.status !== 0) throw new Error(listing.error?.message || listing.stderr);
  let count = 0; let failures = 0;
  for (const name of [...new Set(listing.stdout.split('\0').filter(n => n.endsWith('.md')))].sort()) {
    const file = path.join(root, name);
    if (!fs.existsSync(file)) continue;
    const relative = path.relative(root, fs.realpathSync(file));
    if (relative === '..' || relative.startsWith(`..${path.sep}`) || path.isAbsolute(relative)) throw new Error(`Refusing symlink outside checkout: ${name}`);
    const lines = fs.readFileSync(file, 'utf8').split(/\r?\n/);
    let fence = null; let body = [];
    for (let i = 0; i < lines.length; i++) {
      const match = lines[i].match(/^ {0,3}(?:> ?)*(?:(?:[-+*]|\d+[.)]) +)?(`{3,}|~{3,})(.*)$/);
      if (!fence && match) {
        fence = { char: match[1][0], length: match[1].length, language: match[2].trim().split(/\s/)[0], quoted: lines[i].trimStart().startsWith('>'), start: i + 1 };
        body = [];
      } else if (fence && match && match[1][0] === fence.char && match[1].length >= fence.length && !match[2].trim()) {
        if (fence.language === 'mermaid') {
          count++;
          try { await mermaid.parse(body.join('\n')); }
          catch (error) { failures++; process.stderr.write(`${name}:${fence.start}: invalid Mermaid: ${error.message}\n`); }
        }
        fence = null;
      } else if (fence) body.push(fence.quoted ? lines[i].replace(/^ {0,3}(?:> ?)+/, '') : lines[i]);
    }
    if (fence) { failures++; process.stderr.write(`${name}:${fence.start}: unclosed fence; cannot complete syntax check\n`); }
  }
  process.stdout.write(`mermaid: ${count} diagrams parsed with Mermaid ${version}; ${failures} failure(s)\n`);
  window.close();
  process.exitCode = failures ? 1 : 0;
} catch (error) {
  process.stderr.write(`SETUP ERROR: ${error.message}\nRun npm ci --ignore-scripts --prefix tools/docs; see tools/docs/README.md\n`);
  process.exitCode = 2;
}
