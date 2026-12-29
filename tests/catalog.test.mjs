import test from 'node:test';import assert from 'node:assert/strict';import {readFile,readdir} from 'node:fs/promises';import {execFileSync} from 'node:child_process';
const catalogue=JSON.parse(await readFile(new URL('../catalog.json',import.meta.url)));
test('catalogue matches all standalone modules and has unique registrations',async()=>{const names=await readdir(new URL('../controls/',import.meta.url));assert.equal(names.length,catalogue.length);assert.equal(new Set(catalogue.map(c=>c.slug)).size,catalogue.length);for(const c of catalogue){const url=new URL('../controls/'+c.slug+'.mjs',import.meta.url),s=await readFile(url,'utf8');assert.ok(s.includes("customElements.define('"+c.tag+"'"));assert.ok(s.includes('data:image/webp;base64,'));assert.ok(s.includes('prefers-reduced-motion'));execFileSync(process.execPath,['--check',url.pathname]);}});
test('original WebP files have RIFF and WEBP signatures',async()=>{for(const f of await readdir(new URL('../assets/',import.meta.url))){const b=await readFile(new URL('../assets/'+f,import.meta.url));assert.equal(b.subarray(0,4).toString(),'RIFF');assert.equal(b.subarray(8,12).toString(),'WEBP')}});
test('every embedded WebP matches a distinct original asset, and all assets are used',async()=>{
 const {createHash}=await import('node:crypto');const digest=b=>createHash('sha256').update(b).digest('hex');
 const files=await readdir(new URL('../assets/',import.meta.url));const assets=new Set();
 for(const f of files){const h=digest(await readFile(new URL('../assets/'+f,import.meta.url)));assert.ok(!assets.has(h),'Duplicate artwork: '+f);assets.add(h)}
 const embedded=new Set();for(const c of catalogue){const s=await readFile(new URL('../controls/'+c.slug+'.mjs',import.meta.url),'utf8');for(const m of s.matchAll(/data:image\/webp;base64,([A-Za-z0-9+/=]+)/g)){const h=digest(Buffer.from(m[1],'base64'));assert.ok(assets.has(h),'Missing source artwork: '+c.slug);embedded.add(h)}}
 assert.equal(embedded.size,assets.size,'Unexpected unused original artwork');
});
