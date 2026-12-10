# RAM MUSIC
ร้องเพลงถ่ายวิดีโอเซลฟี่ (Selfie Sing) — ข้อมูลเพลงจาก YT Music ผ่าน ytmusicapi, หลังบ้าน Vercel (Python)

## Deploy (แยกหน้าบ้าน / หลังบ้าน)
- **หน้าบ้าน** `public/` → Firebase Hosting
- **หลังบ้าน** `api/` → Vercel (Python)

### 1) หลังบ้าน (Vercel) — ทำก่อน
1. `npm i -g vercel` แล้วรัน `vercel --prod` ในโฟลเดอร์นี้ (หรือ push GitHub แล้ว Import ที่ vercel.com)
2. จดโดเมนที่ได้ เช่น `https://ram-music.vercel.app` ทดสอบ `https://.../api/search?q=ลิซ่า`
3. (ไม่บังคับ) ตั้ง Environment Variable `ALLOWED_ORIGIN` = `https://<project>.web.app` เพื่อจำกัด CORS ให้เฉพาะเว็บคุณ (ค่าเริ่มต้น `*`)

### 2) หน้าบ้าน (Firebase)
1. แก้ `public/config.js` ให้ `API_BASE` ชี้ไปโดเมน Vercel จากข้อ 1
2. แก้ `.firebaserc` ใส่ Firebase project ID (หรือรัน `firebase use --add`)
3. `npm i -g firebase-tools && firebase login && firebase deploy --only hosting`

> ถ้าแก้ API แล้ว deploy ใหม่ที่ Vercel อย่างเดียว ไม่ต้อง deploy Firebase ซ้ำ และกลับกัน

## โครงสร้าง
- `api/search.py` ค้นหาเพลง · `api/home.py` หน้าหลัก · `api/song.py` รายละเอียด/ความยาวเพลง
- `public/` หน้าเว็บ (index.html, style.css, app.js)
- ประวัติการร้องเก็บในเครื่องผู้ใช้ (IndexedDB)

## หมายเหตุ
- เสียงเพลงเล่นผ่าน YouTube IFrame Player (ปรับเสียงด้วย setVolume) ส่วนวิดีโอที่อัดคือกล้อง + ไมค์ ถ้าไม่ใส่หูฟังจะมีเสียงเพลงลอดเข้าไมค์
- ต้องเปิดผ่าน HTTPS (Firebase Hosting ให้อยู่แล้ว) กล้อง/ไมค์ถึงจะใช้ได้
- ถ้าโปรเจกต์เดิมของคุณโหลด `<am-lyrics>` จากสคริปต์อื่น ให้แก้แท็ก `<script type="module">` ท้าย index.html ให้ตรงกัน
