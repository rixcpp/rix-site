import { createServer } from 'node:http';
import { readFile, stat } from 'node:fs/promises';
import { resolve, join, extname } from 'node:path';
import { watch } from 'node:fs';
import { spawnSync } from 'node:child_process';
const root = resolve(new URL('../dist',import.meta.url).pathname);
const types = {'.html':'text/html; charset=utf-8','.css':'text/css; charset=utf-8','.js':'text/javascript; charset=utf-8','.json':'application/json; charset=utf-8','.svg':'image/svg+xml','.png':'image/png','.woff2':'font/woff2','.xml':'application/xml; charset=utf-8','.txt':'text/plain; charset=utf-8'};
const port = Number(process.env.PORT || 4173);
const project = resolve(root,'..');
const build = () => {
  const result=spawnSync(process.execPath,['scripts/build.mjs'],{cwd:project,stdio:'inherit'});
  if (result.status !== 0) console.error('Build failed; serving previous output if available.');
};
if (!process.env.RIX_PREVIEW_ONLY) {
  build();
  let timer;
  for (const path of ['content','public','src']) {
    watch(join(project,path),{recursive:true},() => {
      clearTimeout(timer);
      timer=setTimeout(build,120);
    });
  }
  watch(join(project,'scripts'),{recursive:true},() => {clearTimeout(timer);timer=setTimeout(build,120);});
}
const server=createServer(async (req,res) => {
  let path;
  try { path = decodeURIComponent(new URL(req.url,'http://localhost').pathname); }
  catch { res.writeHead(400); res.end('Bad request'); return; }
  const file = resolve(join(root,path.endsWith('/') ? path+'index.html' : path));
  if (!file.startsWith(root+'/')) { res.writeHead(403); res.end('Forbidden'); return; }
  try {
    const info = await stat(file);
    if (!info.isFile()) throw Error('not a file');
    const body = await readFile(file);
    res.writeHead(200,{'content-type':types[extname(file)] || 'application/octet-stream','cache-control':'no-cache','x-content-type-options':'nosniff'});
    res.end(body);
  } catch (error) {
    if (error.code === 'ENOENT' || error.code === 'ENOTDIR') {
      let page;
      try { page=await readFile(join(root,'404.html')); }
      catch { page=Buffer.from('<!doctype html><title>Page not found</title><h1>Page not found</h1>'); }
      res.writeHead(404,{'content-type':'text/html; charset=utf-8','cache-control':'no-cache','x-content-type-options':'nosniff'});
      res.end(page);
    } else {
      console.error(`Preview read failed: ${error.message}`);
      res.writeHead(500,{'content-type':'text/plain; charset=utf-8'});
      res.end('Preview read failed');
    }
  }
});
server.on('error',error => { console.error(`Preview could not listen on port ${port}: ${error.message}`); process.exitCode=1; });
server.listen(port, '127.0.0.1', () => console.log(`Rix static preview: http://127.0.0.1:${port}/`));
