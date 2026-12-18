#!/usr/bin/env python3
from pathlib import Path
import os,hashlib,urllib.request,shutil,tempfile,datetime
base='https://raw.githubusercontent.com/yunknet/pg-vendas-lara-castelli/a5e4ad02e3e100e4e4ad9e8db2893015011aa602/dist/'
checks={'assets/guia-lara.jpg': 'dc871da7cef778f5ffcc4c01239d2e6db7f0f35044dba040e31b4d723d2f54ae', 'guia-lara-castelli.pdf': '0e0f742a06143c3e6b161af42f88744402def9b02472d857d15eb82977135225', 'index.html': '17cdd36178fbb46e1f858f05af9f750645ac54f22e96f02c45d263bbcf88fb54'}
def sha(data):return hashlib.sha256(data).hexdigest()
def matches(p):
    return p.is_file() and not p.is_symlink() and p.stat().st_size<150000 and sha(p.read_bytes().replace(b'\r\n',b'\n').strip())=='e0c76bf14d25487e6d97360f7025103c9a4f5bc592f6684c64cc26473da54c1c'
found=set()
for root in ['/var/www','/opt','/srv','/home','/usr/share/nginx/html','/root']:
    for d,dirs,names in os.walk(root):
        dirs[:]=[s for s in dirs if not s.startswith('.') and s not in ('node_modules','backups','venv','docker','backup')]
        if 'index.html' in names and matches(Path(d,'index.html')) and Path(d,'assets/ofertas.css').is_file():found.add(Path(d).resolve())
if len(found)!=1:raise SystemExit('Nenhuma alteração. Diretórios compatíveis: '+str(found))
root=found.pop()
if (root/'assets').is_symlink():raise SystemExit('Verifique o diretório de assets.')
data={}
for name,digest in checks.items():
    b=urllib.request.urlopen(base+name,timeout=45).read()
    if sha(b)!=digest:raise SystemExit('Arquivo divergente: '+name)
    data[name]=b
backup=Path('/root','backup-lara-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
backup.mkdir(mode=0o700)
print('Backup:',backup,'Destino:',root)
for name in checks:
    f=root/name
    if f.is_symlink():raise SystemExit('Link inesperado')
    if f.exists():shutil.copy2(f,backup/f.name)
if not matches(root/'index.html'):raise SystemExit('A página mudou. Cancelado.')
for name,b in data.items():
    f=root/name
    with tempfile.NamedTemporaryFile(dir=f.parent,delete=False) as temp:
        temp.write(b)
        os.fchmod(temp.fileno(),0o644)
    os.replace(temp.name,f)
print('Arquivos instalados. Verificando domínio...')
for name in checks:
    url='https://laracastelli.mivaia.com/'+('' if name=='index.html' else name)+'?v=a5e4ad0'
    if sha(urllib.request.urlopen(url,timeout=40).read())!=checks[name]:raise SystemExit('Confira o destino ou cache de '+url)
print('Site e PDF verificados.')
