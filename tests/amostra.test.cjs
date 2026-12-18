const fs=require('node:fs'),assert=require('node:assert/strict'),path=require('node:path');
const base=path.join(__dirname,'../dist');
const html=fs.readFileSync(path.join(base,'index.html'),'utf8');
assert.equal(html.match(/id="amostra"/g).length,1);
assert.ok(html.indexOf('id="amostra"')<html.indexOf('id="garantia"'));
assert.match(html,/href="guia-lara-castelli.pdf" download="guia-lara-castelli.pdf"/);
assert.equal(fs.readFileSync(path.join(base,'guia-lara-castelli.pdf')).subarray(0,5).toString(),'%PDF-');
assert.ok(fs.statSync(path.join(base,'assets/guia-lara.jpg')).size>1000);
console.log('OK - amostra, capa e PDF');
