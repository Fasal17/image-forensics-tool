#!/usr/bin/env python3
import argparse, os, json, hashlib, math
from io import BytesIO
from datetime import datetime, timezone
from PIL import Image, ImageChops, ImageEnhance
import exifread
import numpy as np
from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax

console = Console()

BASE_DIR = "/opt/imgforensicx"
OFFLINE_DB = f"{BASE_DIR}/offline_geo.json"

# ------------------ UTILITIES ------------------

def hash_file(path):
    hashes = {"MD5": hashlib.md5(), "SHA1": hashlib.sha1(), "SHA256": hashlib.sha256()}
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            for h in hashes.values():
                h.update(chunk)
    return {k: v.hexdigest() for k, v in hashes.items()}

def dms_to_decimal(dms, ref):
    deg, min, sec = [float(x.num) / float(x.den) for x in dms]
    dec = deg + min / 60 + sec / 3600
    return -dec if ref in ["S", "W"] else dec

def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlambda/2)**2
    return 2 * R * math.atan2(math.sqrt(a), math.sqrt(1 - a))

# ------------------ OFFLINE GEOLOOKUP ------------------

def offline_geolocation(lat, lon):
    if not os.path.isfile(OFFLINE_DB):
        return {}

    with open(OFFLINE_DB) as f:
        db = json.load(f)

    nearest, min_d = None, float("inf")
    for city in db.get("cities", []):
        d = haversine(lat, lon, city["lat"], city["lon"])
        if d < min_d:
            min_d, nearest = d, city

    if nearest:
        return {
            "Country": nearest["country"],
            "Nearest_City": nearest["name"],
            "Distance_km": round(min_d, 2),
            "Confidence": "Approximate (offline dataset)"
        }

    return {}

# ------------------ FORENSICS ------------------

def generate_ela(image_path, out_path):
    with Image.open(image_path) as source, BytesIO() as buffer:
        original = source.convert("RGB")
        original.save(buffer, "JPEG", quality=90)
        buffer.seek(0)
        with Image.open(buffer) as recompressed:
            diff = ImageChops.difference(original, recompressed.convert("RGB"))
            with open(out_path, "xb") as output:
                ImageEnhance.Brightness(diff).enhance(20).save(output, format="JPEG")

def prnu_analysis(image_path):
    try:
        import cv2
    except ImportError:
        return {"Error": "OpenCV not installed – PRNU skipped"}

    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        return {}

    var = np.var(cv2.Laplacian(img, cv2.CV_64F))
    return {
        "Laplacian_Variance": round(float(var), 4),
        "Interpretation": "Image detail/blur heuristic; not a validated PRNU estimate"
    }

# ------------------ ADVANCED ANALYSIS ------------------

def image_properties(image_path):
    with Image.open(image_path) as img:
        w, h = img.size
        return {
            "Format": img.format,
            "Width": w,
            "Height": h,
            "Megapixels": round((w * h) / 1_000_000, 3),
            "Color_Mode": img.mode
        }

def compression_analysis(tags, props):
    indicators = []
    if props["Megapixels"] < 1:
        indicators.append("Low megapixel count")
    if props["Format"] != "JPEG":
        indicators.append("Input is not JPEG; recompression inference is not applicable")

    return {
        "JPEG_Recompression_Likely": None,
        "Indicators": indicators
    }

def metadata_wipe_analysis(tags):
    indicators = []

    if "Image Make" not in tags and "Image Model" not in tags:
        indicators.append("Camera make/model missing")
    if "EXIF DateTimeOriginal" not in tags:
        indicators.append("Original capture timestamp missing")
    if "GPS GPSLatitude" not in tags:
        indicators.append("GPS metadata missing")

    return {
        "Likelihood": "Undetermined",
        "Indicators": indicators,
        "Conclusion": "Metadata fields absent; cause unknown"
        if indicators else "Checked fields present; authenticity not established"
    }

def social_media_detection(image_path, tags):
    indicators = []
    fname = os.path.basename(image_path).lower()

    if fname.startswith("img-") and "-wa" in fname:
        indicators.append("Filename resembles a messaging-app pattern (unverified)")
    if "Image Make" not in tags and "GPS GPSLatitude" not in tags:
        indicators.append("Camera make and GPS latitude absent")

    with Image.open(image_path) as img:
        if img.size[0] * img.size[1] < 1_000_000:
            indicators.append("Image resolution below one megapixel")

    return {
        "Suspected_Source": "Unknown",
        "Confidence": "Unverified",
        "Indicators": indicators
    }

def timeline_analysis(tags):
    return {
        "EXIF_Timestamp_Present": "EXIF DateTimeOriginal" in tags,
        "Conclusion": "Original capture time cannot be established"
        if "EXIF DateTimeOriginal" not in tags else "EXIF timestamp present"
    }

# ------------------ MAIN ANALYSIS ------------------

def analyze(image_path):
    result = {
        "File": image_path,
        "Analysis_Timestamp": datetime.now(timezone.utc).isoformat(),
        "Hashes": hash_file(image_path),
        "GPS_Data": {},
        "Offline_Geolocation": {},
        "Image_Properties": {},
        "Compression_Analysis": {},
        "Metadata_Wipe_Analysis": {},
        "Distribution_Source_Analysis": {},
        "Timeline_Analysis": {},
        "PRNU": {},
        "ELA": {},
        "Investigator_Summary": {},
        "Confidence_Statement": {}
    }

    with open(image_path, "rb") as f:
        tags = exifread.process_file(f)

    # GPS
    if all(key in tags for key in ("GPS GPSLatitude", "GPS GPSLatitudeRef", "GPS GPSLongitude", "GPS GPSLongitudeRef")):
        lat = dms_to_decimal(tags["GPS GPSLatitude"].values, tags["GPS GPSLatitudeRef"].values)
        lon = dms_to_decimal(tags["GPS GPSLongitude"].values, tags["GPS GPSLongitudeRef"].values)
        result["GPS_Data"] = {"Latitude": lat, "Longitude": lon}
        result["Offline_Geolocation"] = offline_geolocation(lat, lon)

    # Analyses
    props = image_properties(image_path)
    result["Image_Properties"] = props
    result["Compression_Analysis"] = compression_analysis(tags, props)
    result["Metadata_Wipe_Analysis"] = metadata_wipe_analysis(tags)
    result["Distribution_Source_Analysis"] = social_media_detection(image_path, tags)
    result["Timeline_Analysis"] = timeline_analysis(tags)

    # PRNU
    result["PRNU"] = prnu_analysis(image_path)

    # ELA
    ela_path = image_path + "_ELA.jpg"
    generate_ela(image_path, ela_path)
    result["ELA"] = {"Image": ela_path}

    # Human-readable summary
    result["Investigator_Summary"] = {
        "Authenticity": "Undetermined",
        "Likely_Distribution_Channel": result["Distribution_Source_Analysis"]["Suspected_Source"],
        "Location_Recoverable": bool(result["GPS_Data"]),
        "Location_Note": "Coordinates are reported only from present metadata; location is not independently verified",
        "Evidentiary_Value": "Not assessed"
    }

    result["Confidence_Statement"] = {
        "Overall_Confidence": "Not established",
        "Limitations": [
            "Missing metadata does not establish removal or distribution source",
            "ELA and image detail indicators cannot establish authenticity"
        ]
    }

    return result

# ------------------ ENTRY ------------------

def main():
    parser = argparse.ArgumentParser(description="IMGForensicX – Offline DFIR Image Scanner")
    parser.add_argument("-i", "--image", required=True, help="Image file")
    parser.add_argument("-o", "--output", help="Save JSON report")
    args = parser.parse_args()

    if not os.path.isfile(args.image):
        parser.error("Image not found")

    console.print(Panel("[bold cyan]IMGForensicX – OFFLINE FORENSIC ANALYSIS[/bold cyan]"))
    if args.output and os.path.exists(args.output):
        parser.error("Output already exists; choose a new report path")
    try:
        report = analyze(args.image)
        data = json.dumps(report, indent=4)
        console.print(Syntax(data, "json", theme="monokai"))
        if args.output:
            with open(args.output, "x", encoding="utf-8") as f:
                f.write(data)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"Analysis incomplete: {type(exc).__name__}\n")

if __name__ == "__main__":
    main()
