# 📶 NFC Review Card Writer

Blank NFC card ko **tap-to-review card** banao — customer phone tap kare, seedha Google review page khule. QR scan ki zaroorat nahi. WhatsApp, website, vCard contact aur plain text bhi likh sakte ho.

**Free, no sign-up.** Card likhna tumhare phone/computer me hota hai — koi data server par nahi jata.

## ▶ Watch the tutorial



https://github.com/user-attachments/assets/736b490d-c76e-4d91-9501-5377f7825398


## Kaunsa tareeka kis ke liye? (Platform table)

| Platform | Card likh sakte ho? | Kya chahiye |
|---|---|---|
| **Android phone (Chrome)** | ✅ Seedha browser se | NFC wala Android phone, Chrome me `index.html` kholo |
| **Android app (APK)** | ✅ Seedha app se | `NfcCardWriter-v1.0.apk` install karo (Releases) |
| **iPhone** | ⚠️ Browser se nahi, app se haan | Free **NFC Tools** iOS app (neeche steps). Link yahi web tool se banao |
| **Windows / Mac laptop** | ⚠️ Sirf USB reader ke saath | **ACR122U USB NFC reader** (~₹1,500–2,500) + `windows_nfc_writer.py` |
| **PWA (installable web app)** | Link/QR banana sab par; likhna Android Chrome par | Browser menu → "Install app / Add to Home Screen" |

> **Sach ye hai:** Windows/Mac laptop me NFC writer hardware nahi hota, aur Apple iPhone browser ko NFC likhne nahi deta. Isliye upar wale raaste hi asal hain — koi website akele laptop/iPhone se card nahi likh sakti.

## 1. Web tool / PWA (`index.html`)

1. Android phone par Chrome me page kholo (ya PWA install kar lo — home screen par app jaisa chalega, offline bhi).
2. **⭐ Google Review** chuno, apna **Place ID** daalo (ya seedha review link paste karo). Review link apne aap banega:
   `https://search.google.com/local/writereview?placeid=YOUR_PLACE_ID`
3. **📶 Write to Card** dabao, blank card phone ke peeche lagao, beep tak mat hatao.
4. **📖 Read Card** se check karo card me kya likha hai.
5. Backup ke liye **QR print card** bhi banta hai — print karke counter par lagao, bina NFC wale phone ke liye.

Place ID dhundhne ke liye: [Google Place ID Finder](https://developers.google.com/maps/documentation/javascript/examples/places-placeid-finder) par apni dukaan search karo.

## 2. Android APK

`NfcCardWriter-v1.0.apk` (package `com.codyguy.nfccardwriter`, Android 8.0+) — Google Review / WhatsApp / Website / Text likho, card padho, NFC foreground dispatch ke saath. Koi internet, koi account nahi.

**APK build notes:** manual pipeline, koi Gradle nahi —
`aapt2 compile → aapt2 link → javac (-cp android.jar) → d8 → zip pack → zipalign → apksigner`.
Source `~/workspace/nfc-card-writer-app/` me hai (`app/src/main/java/com/codyguy/nfccardwriter/MainActivity.java`, `build.sh`). Plain Android APIs only, koi external library nahi. Signed APK v1.0, versionCode 1.

## 3. Windows / Mac / Linux — USB reader script

Hardware: **ACR122U** (ya koi bhi nfcpy-supported USB NFC reader). Bina reader ke laptop card nahi likh sakta.

```bash
pip install nfcpy
python windows_nfc_writer.py --place-id ChIJN1t_tDeuEmsRUsoyG83frY4
python windows_nfc_writer.py --url https://g.page/r/xxxx/review
python windows_nfc_writer.py --whatsapp 919876543210 --message "Hello!"
python windows_nfc_writer.py --website https://yourshop.in
python windows_nfc_writer.py --read
python windows_nfc_writer.py          # interactive menu
```

Windows par ACR122U ka driver ACS ki site se install karna pad sakta hai. Dusra NFC software band rakho, warna reader busy milega.

## 4. iPhone — NFC Tools app route

Apple browser ko NFC write nahi karne deta, isliye iPhone par ye steps hain (iPhone XS ya uske baad ke model):

1. App Store se free **NFC Tools** app install karo.
2. Is web tool se apna review/WhatsApp link banao aur copy karo.
3. NFC Tools kholo → **Write** tab → **Add a record** → **URL** → link paste karo → OK.
4. **Write** dabao aur card iPhone ke **upar wale hisse** ke peeche lagao.
5. "Write successful" aaye to dusre phone se tap karke test karo.

## Kaunsa blank card kharidein?

**NTAG213 / NTAG215** PVC card ya sticker. India me bulk me ₹15–50/piece, single piece ₹150–200 ke aas-paas. Review link chhota hota hai, NTAG213 (144 bytes) kaafi hai; lambe link/vCard ke liye NTAG215 (504 bytes) lo.

Galti ho jaye to card dobara likh sakte ho — purana link replace ho jata hai (jab tak card lock na kiya ho).

## Files

- `index.html` — web tool + PWA (`manifest.webmanifest`, `sw.js`, icons)
- `windows_nfc_writer.py` — Windows/Mac/Linux USB reader script (nfcpy)
- Android APK — Releases me `NfcCardWriter-v1.0.apk`

## Support / Donate

Ye tool free hai. Kaam aaya to support karo: [GitHub Sponsors ❤️](https://github.com/sponsors/CodyGuyIND)

MIT License — use, copy, change, becho, bas copyright notice rakho.
