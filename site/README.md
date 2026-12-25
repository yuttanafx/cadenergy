# วิธีเอาขึ้น GitHub Pages (มีหน้าล็อกอิน)

โฟลเดอร์ในชุดนี้
- `upload-to-github/` — อัปโหลดโฟลเดอร์นี้ขึ้น GitHub (มี `index.html` ที่เข้ารหัสแล้ว และ `.nojekyll`)
- `keep-private/` — เก็บไว้กับตัวเอง **ห้ามอัปโหลด** (มี `app.html` ต้นฉบับที่ไม่เข้ารหัส และ `encrypt.py`)

## ขั้นตอน
1. สร้าง repository ใหม่บน GitHub (เช่นชื่อ `hybrid-design`) ต้องเป็น Public สำหรับบัญชีฟรี
2. กด Add file → Upload files แล้วลากไฟล์ `index.html` และ `.nojekyll` จาก `upload-to-github/` ขึ้นไป แล้ว Commit
3. ไปที่ Settings → Pages → Source: Deploy from a branch → Branch: `main` / `(root)` → Save
4. รอ 1–2 นาที เปิดที่ `https://<ชื่อผู้ใช้>.github.io/<ชื่อ repo>/`

## เปลี่ยนชื่อผู้ใช้/รหัสผ่าน
```
cd keep-private
pip install cryptography
python3 encrypt.py --user ชื่อใหม่ --password 'รหัสใหม่ที่ยาวและเดายาก'
```
แล้วอัปโหลด `upload-to-github/index.html` ใหม่ทับของเดิม

## ข้อควรรู้เรื่องความปลอดภัย
- เป็นการล็อกอินฝั่งเบราว์เซอร์ เนื้อหาถูกเข้ารหัส AES-256 ด้วยรหัสผ่าน ไม่มีรหัสผ่านฝังอยู่ในโค้ด
- ไฟล์ใน repo Public ใครก็ดาวน์โหลดไฟล์ที่เข้ารหัสไปลองเดารหัสแบบออฟไลน์ได้ จึงควรใช้รหัสผ่านยาว 12 ตัวขึ้นไป
- ถ้าต้องการล็อกอินจริงที่ปิดกั้นฝั่งเซิร์ฟเวอร์ ต้องใช้ repo Private ร่วมกับ GitHub Pages แบบเสียเงิน หรือบริการอย่าง Cloudflare Access / Netlify
