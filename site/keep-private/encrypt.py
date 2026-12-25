#!/usr/bin/env python3
"""สร้างหน้า index.html แบบมีล็อกอิน (เข้ารหัสเนื้อหาด้วยรหัสผ่าน)
ใช้:  python3 encrypt.py --user admin --password 'รหัสใหม่ยาวๆ' [--src app.html] [--out ../upload-to-github/index.html]
ต้องติดตั้ง:  pip install cryptography
"""
import argparse, base64, os, json
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

ITER = 250_000
SHELL = r'''<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>เข้าสู่ระบบ</title>
<style>
:root{--bg:#f4f1ec;--fg:#222;--card:#fff;--ac:#2e9e3e}
@media (prefers-color-scheme:dark){:root{--bg:#1b1d22;--fg:#eee;--card:#2a2d34}}
html,body{margin:0;height:100%;background:var(--bg);color:var(--fg);font:15px system-ui,sans-serif}
body{display:grid;place-items:center}
form{width:min(92vw,340px);background:var(--card);padding:22px;border-radius:14px;box-shadow:0 4px 24px #0003;display:grid;gap:12px}
h1{margin:0 0 2px;font-size:19px}p{margin:0;opacity:.7;font-size:13px}
input,button{font:inherit;padding:11px 12px;border-radius:9px;border:1px solid #8884;background:transparent;color:inherit}
button{background:var(--ac);color:#fff;border:0;font-weight:600}
button:disabled{opacity:.6}
#err{color:#d62828;min-height:1.2em;font-size:13px}
</style></head><body>
<form id="f" autocomplete="on">
<h1>ชุดงานออกแบบ 3D + 2D</h1><p>กรุณาเข้าสู่ระบบเพื่อดูเนื้อหา</p>
<input id="u" name="username" autocomplete="username" placeholder="ชื่อผู้ใช้" required>
<input id="p" name="password" type="password" autocomplete="current-password" placeholder="รหัสผ่าน" required>
<button id="b">เข้าสู่ระบบ</button><div id="err"></div>
</form>
<script>
const D=__DATA__;
const b64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
async function open_(user,pass){
  const enc=new TextEncoder();
  const km=await crypto.subtle.importKey('raw',enc.encode(user+':'+pass),'PBKDF2',false,['deriveKey']);
  const key=await crypto.subtle.deriveKey({name:'PBKDF2',salt:b64(D.s),iterations:D.i,hash:'SHA-256'},km,{name:'AES-GCM',length:256},false,['decrypt']);
  const buf=await crypto.subtle.decrypt({name:'AES-GCM',iv:b64(D.v)},key,b64(D.c));
  return new TextDecoder().decode(buf);
}
function go(html){document.open();document.write(html);document.close();}
const f=document.getElementById('f'),err=document.getElementById('err'),btn=document.getElementById('b');
f.onsubmit=async e=>{e.preventDefault();err.textContent='';btn.disabled=true;btn.textContent='กำลังตรวจสอบ...';
  const u=document.getElementById('u').value.trim(),p=document.getElementById('p').value;
  try{const html=await open_(u,p);try{sessionStorage.setItem('k',JSON.stringify([u,p]));}catch(_){}go(html);}
  catch(_){err.textContent='ชื่อผู้ใช้หรือรหัสผ่านไม่ถูกต้อง';btn.disabled=false;btn.textContent='เข้าสู่ระบบ';}};
(async()=>{try{const k=JSON.parse(sessionStorage.getItem('k')||'null');if(k){go(await open_(k[0],k[1]));}}catch(_){try{sessionStorage.removeItem('k');}catch(__){}}})();
</script></body></html>'''

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--user', required=True)
    ap.add_argument('--password', required=True)
    ap.add_argument('--src', default='app.html')
    ap.add_argument('--out', default='../upload-to-github/index.html')
    a = ap.parse_args()
    html = open(a.src, encoding='utf-8').read().encode()
    salt, iv = os.urandom(16), os.urandom(12)
    key = PBKDF2HMAC(hashes.SHA256(), 32, salt, ITER).derive(f'{a.user}:{a.password}'.encode())
    ct = AESGCM(key).encrypt(iv, html, None)
    data = {'s': base64.b64encode(salt).decode(), 'v': base64.b64encode(iv).decode(),
            'i': ITER, 'c': base64.b64encode(ct).decode()}
    open(a.out, 'w', encoding='utf-8').write(SHELL.replace('__DATA__', json.dumps(data)))
    print('เขียนไฟล์แล้ว:', a.out)

if __name__ == '__main__':
    main()
