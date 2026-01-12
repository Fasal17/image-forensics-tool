## 🎯 Purpose & Scope

IMGForensicX is designed to help investigators answer questions such as:

- Has image metadata been stripped or altered?
- Was the image likely shared via WhatsApp or a messaging platform?
- Can GPS/location information be recovered?
- Has the image been recompressed or resized?
- Is there evidence of image manipulation or tampering?
- What are the limitations of the available evidence?

⚠️ The tool **does NOT attempt impossible recovery**, such as extracting GPS data
from images where metadata has already been removed.

---

## 🔍 Key Features

- 🔐 **Cryptographic Hashing**
  - MD5, SHA1, SHA256 for evidence integrity and chain-of-custody

- 📍 **GPS & Offline Geolocation**
  - Extracts GPS EXIF data if present
  - Performs approximate offline geolocation (no internet required)

- 🧹 **Metadata Wipe Detection**
  - Identifies missing camera, timestamp, and GPS metadata
  - Flags likely anti-forensics or platform stripping

- 📱 **Messaging Platform Detection**
  - Detects WhatsApp / messaging-app redistribution
  - Uses filename patterns, EXIF absence, resolution reduction, and recompression indicators

- 🧬 **PRNU Heuristic Analysis**
  - Estimates camera sensor noise patterns
  - Heuristic only (not device identification)

- 🖼️ **ELA (Error Level Analysis)**
  - Generates ELA heatmap images for tampering review
  - Used as supporting forensic evidence

- 📦 **Compression & Re-encoding Analysis**
  - Detects JPEG recompression and resizing
  - Identifies messaging-app compression behavior

- 📊 **Investigator-Friendly Output**
  - Structured JSON report
  - Human-readable investigator summary
  - Confidence and limitation statements

- 🌐 **Fully Offline**
  - No APIs
  - No cloud services
  - Safe for restricted environments

---

## ⚠️ Important Forensic Notes

- **Exact location cannot be recovered** if GPS metadata is stripped (e.g., WhatsApp images)
- **PRNU analysis is heuristic**, not camera fingerprint identification
- **ELA is not standalone proof** and must be interpreted alongside other indicators
- Conclusions are **probabilistic**, not absolute

This design ensures the tool remains **court-defensible and ethically sound**.

---

## 🛠️ Installation (Kali Linux – Recommended)

Kali Linux uses an **externally managed Python environment (PEP 668)**.  
To avoid breaking system Python, **use a virtual environment**.

### 1️⃣ Install virtual environment support (one-time)
```bash
sudo apt install -y python3-venv
````

---

### 2️⃣ Clone the repository

```bash
git clone https://github.com/Fasal17/imgforensicx.git
cd imgforensicx
```

---

### 3️⃣ Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

Your prompt should now show:

```text
(venv) kali@kali:~/imgforensicx$
```

---

### 4️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Usage

Basic usage:

```bash
python imgforensicx.py -i image.jpg -o report.json
```

This will generate:

* ✔ Colored forensic output in the terminal
* ✔ `report.json` (structured forensic report)
* ✔ `image.jpg_ELA.jpg` (ELA heatmap)

---

## 📄 Example Output (Excerpt)

```json
{
  "Investigator_Summary": {
    "Authenticity": "Image content intact, metadata altered",
    "Likely_Distribution_Channel": "WhatsApp / Messaging App",
    "Location_Recoverable": false,
    "Evidentiary_Value": "Moderate"
  }
}
```

---

## 📁 Output Files Explained

| File            | Description                        |
| --------------- | ---------------------------------- |
| `report.json`   | Full forensic analysis report      |
| `*_ELA.jpg`     | Error Level Analysis visualization |
| Terminal output | Investigator-readable summary      |

---

## 🧪 Tested Environment

* Kali Linux Rolling
* Python 3.11+
* Air-gapped VM (VirtualBox)

---

## ⚖️ Legal & Ethical Disclaimer

This tool is intended for **educational, research, and authorized forensic analysis only**.

The author is **not responsible for misuse** or analysis of data without proper authorization.

---

## 📜 License

MIT License

---

## 👤 Author

**Fasal**
GitHub: [https://github.com/Fasal17](https://github.com/Fasal17)
