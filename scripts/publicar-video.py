from pathlib import Path
import os,hashlib,urllib.request,shutil,tempfile,datetime
root=Path('/var/www/pg-vendas-lara-castelli/dist')
base='https://raw.githubusercontent.com/yunknet/pg-vendas-lara-castelli/98a32d96ef497f5591847db5d596a161dc116086/dist/'
site='https://laracastelli.mivaia.com/'
checks={'assets/lara-massa-magra.mp4':'e9b77cf9c370b29af4cbff20f1ca154440eb2e4fe408771a9455d60e5136a5c6','assets/lara-massa-magra.jpg':'a1c7906eb7fa1b365a174fc9b14a42c2103b5962c3c559f233b1b98192970608','index.html':'822b0d6d0d6389b38b7b97235ebc32741f86ba0171fc27fded739fb2f654c8f1'}
def sha(data):return hashlib.sha256(data).hexdigest()
def fetch(url):return urllib.request.urlopen(url,timeout=120).read()
def check():
    if sha((root/'index.html').read_bytes().replace(b'\r\n',b'\n')) not in ('17cdd36178fbb46e1f858f05af9f750645ac54f22e96f02c45d263bbcf88fb54',checks['index.html']):raise SystemExit('Página modificada. Publicação cancelada.')
check()
data={name:fetch(base+name) for name in checks}
for name,digest in checks.items():
    if sha(data[name])!=digest:raise SystemExit('Falha de integridade em '+name)
backup=Path('/root/backup-lara-video-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
backup.mkdir(mode=0o700)
print('Backup:',backup)
check()
for name in checks:
    f=root/name
    if f.is_symlink():raise SystemExit('Link inesperado')
    if f.exists():shutil.copy2(f,backup/f.name)
    with tempfile.NamedTemporaryFile(dir=f.parent,delete=False) as t:
        t.write(data[name])
        os.fchmod(t.fileno(),0o644)
    os.replace(t.name,f)
    if sha(fetch(site+('' if name=='index.html' else name)+'?v=98a32d9'))!=checks[name]:raise SystemExit('Verifique o cache de '+name)
print('Página, vídeo e capa publicados e verificados.')
