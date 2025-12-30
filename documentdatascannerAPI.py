from __future__ import annotations

import json
import re
from dataclasses import dataclass
from typing import Dict, Optional, Union

import cv2
import numpy as np
from PIL import Image
import pytesseract


_COLON_SPLIT_RE = re.compile(r"\s*[:：﹕]\s*", re.UNICODE)  # normal/fullwidth/other colon variants


@dataclass
class OCRConfig:
    # OCR languages (depends on your tesseract language packs installed)
    # e.g. "eng" or "eng+ara"
    languages: str = "eng"

    # Tesseract tuning:
    # psm 6 = Assume a uniform block of text (often good for documents)
    psm: int = 6
    oem: int = 3  # 3 = default LSTM/legacy combo

    # Preprocess options
    resize_factor: float = 1.8
    use_adaptive_threshold: bool = True
    denoise: bool = True


class DocumentDataScannerAPI:
    """
    Backend-only document OCR + parsing:
    - Reads an image from disk
    - OCRs text
    - Parses each non-empty line:
        - if contains ':' (or colon variants), split into key/value (first colon only)
        - else store as Line_N
    - Returns a dict or JSON string
    """

    def __init__(self, config: Optional[OCRConfig] = None, tesseract_cmd: Optional[str] = None):
        self.config = config or OCRConfig()
        if tesseract_cmd:
            pytesseract.pytesseract.tesseract_cmd = tesseract_cmd

    def scan(self, image_path: str) -> Dict[str, str]:
        """
        Returns extracted fields as a Python dict (JSON-serializable).
        """
        img = self._load_image_cv(image_path)
        img = self._preprocess(img)

        text = self._ocr_to_string(img)
        lines = self._normalize_lines(text)

        extracted: Dict[str, str] = {}
        for line in lines:
            key, value = self._parse_key_value(line)
            if key is not None and value is not None:
                # mimic Swift behavior: only save if both non-empty
                extracted[key] = value
            else:
                line_key = f"Line_{len(extracted) + 1}"  # same style as Swift (dict count-based)
                extracted[line_key] = line

        return extracted

    def scan_json(self, image_path: str, pretty: bool = True) -> str:
        """
        Returns extracted fields as a JSON string.
        """
        data = self.scan(image_path)
        if pretty:
            return json.dumps(data, ensure_ascii=False, indent=2)
        return json.dumps(data, ensure_ascii=False)

    def scan_to_file(self, image_path: str, output_json_path: str) -> str:
        """
        Saves extracted fields to a JSON file, returns the output path.
        """
        payload = self.scan_json(image_path, pretty=True)
        with open(output_json_path, "w", encoding="utf-8") as f:
            f.write(payload)
        return output_json_path

    # ---------- Internals ----------

    def _load_image_cv(self, image_path: str) -> np.ndarray:
        # cv2.imread handles most formats; Pillow fallback can be added if needed
        img = cv2.imread(image_path)
        if img is None:
            # Pillow fallback (helps with some edge cases)
            pil = Image.open(image_path).convert("RGB")
            img = cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
        return img

    def _preprocess(self, bgr: np.ndarray) -> np.ndarray:
        cfg = self.config

        gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)

        if cfg.resize_factor and cfg.resize_factor != 1.0:
            gray = cv2.resize(
                gray,
                None,
                fx=cfg.resize_factor,
                fy=cfg.resize_factor,
                interpolation=cv2.INTER_CUBIC,
            )

        if cfg.denoise:
            gray = cv2.fastNlMeansDenoising(gray, h=12)

        if cfg.use_adaptive_threshold:
            # Adaptive threshold tends to help with phone photos and uneven lighting
            gray = cv2.adaptiveThreshold(
                gray,
                255,
                cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                cv2.THRESH_BINARY,
                31,
                7,
            )
        else:
            # Simple Otsu threshold
            _, gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

        return gray

    def _ocr_to_string(self, img_gray: np.ndarray) -> str:
        cfg = self.config
        # Convert to PIL for pytesseract
        pil_img = Image.fromarray(img_gray)

        tesseract_config = f"--oem {cfg.oem} --psm {cfg.psm}"
        return pytesseract.image_to_string(pil_img, lang=cfg.languages, config=tesseract_config)

    def _normalize_lines(self, text: str) -> list[str]:
        # Split, trim, drop empties, collapse repeated spaces
        lines = []
        for raw in text.splitlines():
            line = raw.strip()
            if not line:
                continue
            line = re.sub(r"\s+", " ", line)
            lines.append(line)
        return lines

    def _parse_key_value(self, line: str) -> tuple[Optional[str], Optional[str]]:
        # Only split if a colon-like separator exists
        if ":" not in line and "：" not in line and "﹕" not in line:
            return None, None

        # Split on the first colon variant only
        # We do this by finding the first match location manually
        m = _COLON_SPLIT_RE.search(line)
        if not m:
            return None, None

        key = line[: m.start()].strip()
        value = line[m.end() :].strip()

        if not key or not value:
            return None, None

        return key, value


if __name__ == "__main__":
    # Example usage:
    api = DocumentDataScannerAPI(OCRConfig(languages="eng", psm=6))
    result_json = api.scan_json("/Users/kot/Documents/CodingProjects/Python/DocuScannerShowcase/assets/tests/42846E95-1DE8-4609-B5C7-7D3F5EC13F21 3.jpg")
    print(result_json)
