# RAM MUSIC
ร้องเพลงถ่ายวิดีโอเซลฟี่ — ข้อมูลเพลงจาก YT Music (ytmusicapi)
โครงสร้างแบบแบน (ไม่มีโฟลเดอร์) อัปโหลด GitHub ได้ตรง ๆ

## ไฟล์ไหนไปไหน
- หน้าบ้าน → Firebase Hosting: `index.html`, `style.css`, `app.js`, `config.js`, `firebase.json`
- หลังบ้าน → Vercel: `home.py`, `search.py`, `song.py`, `_lib.py`, `requirements.txt`, `vercel.json`
  - `/api/home` → home.py · `/api/search?q=` → search.py · `/api/song?videoId=` → song.py

## Deploy
1. Vercel: `vercel --prod` (หรือ Import repo) แล้วจด URL
2. แก้ `config.js` ให้ `API_BASE` = URL Vercel
3. Firebase: `firebase login` → `firebase use --add` (เลือกโปรเจกต์) → `firebase deploy --only hosting`
