import fs from 'node:fs';
import path from 'node:path';
import { defineConfig } from 'vite';

function copyL5eAssets() {
  return {
    name: 'copy-l5e-assets',
    closeBundle() {
      fs.copyFileSync(path.resolve(process.cwd(), '_headers'), path.resolve(process.cwd(), 'dist/_headers'));
      const src = path.resolve(process.cwd(), '__l5e');
      const dest = path.resolve(process.cwd(), 'dist/__l5e');
      if (fs.existsSync(src)) {
        fs.cpSync(src, dest, { recursive: true });
      }
    },
  };
}

export default defineConfig({
  plugins: [copyL5eAssets()],
  server: {
    host: '0.0.0.0',
    port: 3000,
    allowedHosts: true,
  },
  preview: {
    host: '0.0.0.0',
    port: 3000,
    allowedHosts: true,
  },
});
