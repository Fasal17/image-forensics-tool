# IMGForensicX 🕵️‍♂️

**IMGForensicX** is an **offline digital image forensic analysis tool** designed for
DFIR (Digital Forensics & Incident Response), SOC analysis, and academic research.

It performs **metadata analysis, anti-forensics detection, compression analysis,
PRNU heuristics, and ELA tampering visualization** — completely offline.

---

## 🔍 Features

- 🔐 Cryptographic hashing (MD5, SHA1, SHA256)
- 📍 GPS & offline geolocation (if metadata exists)
- 🧹 Metadata wipe detection (anti-forensics)
- 📱 WhatsApp / messaging platform detection
- 🧬 PRNU noise heuristic (camera sensor analysis)
- 🖼️ ELA (Error Level Analysis) heatmap generation
- 📦 Compression & recompression detection
- 📊 Investigator-friendly JSON output
- 🌐 100% offline analysis (air-gapped safe)

---

## ⚠️ Important Notes

- Location **cannot be recovered** if GPS metadata is stripped (e.g. WhatsApp images)
- PRNU analysis is **heuristic**, not device identification
- ELA is **supporting evidence**, not standalone proof

---

## 🛠️ Installation

```bash
git clone https://github.com/Fasal17/imgforensicx.git
cd imgforensicx
pip install -r requirements.txt
