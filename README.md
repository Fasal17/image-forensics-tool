# IMGForensicX — Offline Image Triage

Experimental image analysis utility for authorized evidence review.

## Purpose & Scope

IMGForensicX is designed to help investigators answer questions such as:

- Which metadata fields are present or absent?
- Are there filename or image properties worth documenting?
- Can GPS/location information be recovered?
- What are the image format and dimensions?
- What does a recompression visualization show?
- What are the limitations of the available evidence?

⚠️ The tool **does NOT attempt impossible recovery**, such as extracting GPS data
from images where metadata has already been removed.

---

## 🔍 Key Features

- 🔐 **Cryptographic Hashing**
  - MD5, SHA1, SHA256 for recording file digests (not a complete chain of custody)

- 📍 **GPS & Offline Geolocation**
  - Extracts GPS EXIF data if present
  - Performs approximate offline geolocation (no internet required)

- 🧹 **Metadata Presence Review**
  - Identifies missing camera, timestamp, and GPS metadata
  - Reports missing metadata without establishing why it is absent

- 📱 **Distribution Indicators**
  - Reports possible redistribution indicators; cannot establish platform provenance
  - Uses filename patterns, EXIF absence, resolution reduction, and recompression indicators

- 🧬 **Optional Image Detail Heuristic**
  - Reports Laplacian variance as a detail/blur heuristic; not a validated sensor-noise estimate
  - Heuristic only (not device identification)

- 🖼️ **ELA (Error Level Analysis)**
  - Generates ELA heatmap images for tampering review
  - For visual review only; not proof of manipulation

- 📦 **Compression & Re-encoding Analysis**
  - Reports potential compression and sizing indicators; does not establish recompression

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

- **EXIF GPS coordinates cannot be extracted** if GPS metadata is stripped (e.g., WhatsApp images)
- **Laplacian variance is a detail/blur heuristic**, not PRNU or camera fingerprint identification
- **ELA is not standalone proof** and must be interpreted alongside other indicators
- No validated confidence probabilities or authenticity conclusions are produced

This is an experimental triage utility, not a validated forensic method or a claim of court admissibility.

---

## 🛠️ Installation (Kali Linux – Recommended)

Kali Linux uses an **externally managed Python environment (PEP 668)**.  
To avoid breaking system Python, **use a virtual environment**.

### 1️⃣ Install virtual environment support (one-time)
```bash
sudo apt install -y python3-venv
```

---

### 2️⃣ Clone the repository

```bash
git clone https://github.com/Fasal17/image-forensics-tool.git
cd image-forensics-tool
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
    "Authenticity": "Undetermined",
    "Likely_Distribution_Channel": "Unknown",
    "Location_Recoverable": false,
    "Evidentiary_Value": "Not assessed"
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

## Supported development environment (documented target)

* Kali Linux Rolling
* Python 3.11+
* No external network calls during analysis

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

## Offline regression tests

Run `python -m unittest discover -s tests`. No real evidence files are required. For GPS city lookup, provide your own documented offline city dataset at `/opt/imgforensicx/offline_geo.json`; it is not bundled. OpenCV is optional. Existing report and ELA files are never overwritten; choose a fresh location for each analysis. Make a working copy of evidence and keep derived reports separate from originals.

## Continuous verification

The included GitHub Actions workflow runs offline checks on pushes and pull requests. It does not test external targets or perform real password recovery.
