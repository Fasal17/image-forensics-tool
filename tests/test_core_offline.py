"""Test pure core helpers without optional CLI/EXIF dependencies."""
import ast
import hashlib
import tempfile
import unittest
from pathlib import Path
from io import BytesIO
from PIL import Image, ImageChops, ImageEnhance

source = Path(__file__).resolve().parents[1] / "imgforensicx.py"
tree = ast.parse(source.read_text())
names = {"hash_file", "generate_ela", "image_properties", "metadata_wipe_analysis", "compression_analysis"}
functions = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name in names]
namespace = {"hashlib": hashlib, "Image": Image, "ImageChops": ImageChops, "ImageEnhance": ImageEnhance, "BytesIO": BytesIO}
exec(compile(ast.Module(body=functions, type_ignores=[]), str(source), "exec"), namespace)

class CoreTests(unittest.TestCase):
    def test_generated_image_digest_and_safe_ela(self):
        with tempfile.TemporaryDirectory() as tmp:
            image = Path(tmp) / "input.jpg"
            output = Path(tmp) / "ela.jpg"
            Image.new("RGB", (32, 24), "orange").save(image)
            before = image.read_bytes()
            self.assertEqual(namespace["hash_file"](image)["SHA256"], hashlib.sha256(before).hexdigest())
            namespace["generate_ela"](image, output)
            self.assertEqual(image.read_bytes(), before)
            self.assertEqual(namespace["image_properties"](image)["Width"], 32)
            with self.assertRaises(FileExistsError):
                namespace["generate_ela"](image, output)

    def test_no_unsupported_conclusion(self):
        self.assertEqual(namespace["metadata_wipe_analysis"]({})["Likelihood"], "Undetermined")
        self.assertIsNone(namespace["compression_analysis"]({}, {"Format": "PNG", "Megapixels": 0.5})["JPEG_Recompression_Likely"])
