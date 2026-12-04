// The repository already contains an exported application bundle.
// Copy it without rebundling: preloads and runtime URLs must stay identical.
import { cpSync, mkdirSync, rmSync, existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
const root = fileURLToPath(new URL('../', import.meta.url));
const dist = new URL('../dist/', import.meta.url);
rmSync(dist, { recursive: true, force: true });
mkdirSync(dist, { recursive: true });
for (const item of ['index.html', 'assets', '__l5e', '_headers']) {
  if (!existsSync(root + item)) throw new Error(`Missing build input: ${item}`);
  cpSync(root + item, new URL(item, dist), { recursive: true });
}
console.log('Static production build ready in dist/');
