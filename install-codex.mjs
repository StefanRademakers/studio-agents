#!/usr/bin/env node
// Installs the studio skills for Codex as studio-<name> in ~/.codex/skills (or $CODEX_HOME/skills).
// Run again to update: only folders named studio-* that this script writes are replaced.
import { cp, mkdir, readFile, readdir, rm, writeFile } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { homedir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = fileURLToPath(new URL('.', import.meta.url));
const source = [join(here, 'plugins/studio/skills'), join(here, '../plugins/studio/skills')].find(existsSync);
if (!source) { console.error('The studio skills were not found next to this script.'); process.exit(1); }
const target = join(process.env.CODEX_HOME ?? join(homedir(), '.codex'), 'skills');
await mkdir(target, { recursive: true });
for (const name of await readdir(source)) {
  if (!existsSync(join(source, name, 'SKILL.md'))) continue;
  const folder = join(target, `studio-${name}`);
  await rm(folder, { recursive: true, force: true });
  await cp(join(source, name), folder, { recursive: true });
  const file = join(folder, 'SKILL.md'), text = await readFile(file, 'utf8');
  await writeFile(file, text.replace(/^name:\s*.*$/m, `name: studio-${name}`));
  console.log(`studio-${name}`);
}
console.log(`Installed in ${target}. Restart Codex to load them.`);
