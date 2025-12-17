# SolarSight ☀️

**AI‑Powered Rooftop Solar PV Detection & Verification System**

---

## 1. Executive Summary

**SolarSight** is an end‑to‑end computer vision and geospatial verification system designed to automatically detect and validate rooftop solar photovoltaic (PV) installations using satellite imagery.

The project accepts geographic coordinates (latitude, longitude), retrieves high‑resolution satellite images, runs deep‑learning inference to detect solar panels, applies buffer‑based geospatial validation, estimates installed panel area, and produces audit‑friendly outputs suitable for large‑scale deployment.

The system was engineered with a strong emphasis on **accuracy, explainability, robustness, and auditability**, making it applicable to energy monitoring, subsidy verification, and infrastructure assessment use cases.

---

## 2. System Capabilities

For every input location, SolarSight provides:

* Binary solar presence detection (`has_solar`)
* Calibrated confidence score
* Solar panel area estimation (m²)
* Dynamic buffer‑based validation (1200 sq.ft → 2400 sq.ft)
* Automated Quality Control (QC) classification
* Machine‑readable JSON output
* Human‑readable visual audit overlay

---

## 3. Technical Architecture

```
Excel / Coordinates Input
  ↓
Satellite Image Acquisition
  ↓
Image Quality Control (QC)
  ↓
YOLOv8 + SAHI Inference
  ↓
Geometric Buffer Verification
  ↓
Area Estimation (m²)
  ↓
JSON Output + Visual Overlay
```

---

## 4. Installation & Environment Setup

The pipeline is optimized for **Python 3.10.1**.

### Installation (pip)

```bash
pip install -r requirements.txt
```

---

## 5. Configuration

Create a `.env` file in the project root:

```ini
GOOGLE_MAPS_API_KEY=your_api_key_here
MODEL_PATH=model/best.pt
CONFIDENCE_THRESHOLD=0.25
ZOOM_LEVEL=20
INPUT_FOLDER=input_folder
OUTPUT_FOLDER=predictions
```

⚠️ Do not commit API keys to version control.

---

## 6. Usage Instructions

### Step 1: Prepare Input Data

Place an Excel file named `input_data.xlsx` in `input_folder/` with the following columns:

| sample_id | latitude | longitude |
| --------- | -------- | --------- |

### Step 2: Run the Pipeline

```bash
python main.py
```

### Step 3: Access Results

Outputs are saved in the `predictions/` directory:

* **JSON files**: Structured prediction records
* **Overlay images**: Visual verification artifacts

---

## 7. Image Acquisition Details

* **Source:** Google Maps Static Satellite API
* **Zoom Level:** 20
* **Image Size:** 1024 × 1024 pixels
* **Coordinate System:** WGS‑84

This configuration provides sufficient ground resolution to resolve rooftop‑level PV modules across diverse roof types.

---

## 8. Quality Control (QC) Logic

Before inference, each image is evaluated for verifiability:

* **Brightness Analysis:** Detects heavy shadows or over‑exposure
* **Cloud Detection:** Identifies cloud‑occluded imagery
* **Image Variance Check:** Flags low‑detail or occluded rooftops

QC Outcomes:

| Status         | Meaning                         |
| -------------- | ------------------------------- |
| VERIFIABLE     | Sufficient visual evidence      |
| NOT_VERIFIABLE | Poor image quality or occlusion |

---

## 9. Detection & Inference Strategy

### Model

* **Architecture:** YOLOv8‑Medium
* **Inference Engine:** SAHI (Slicing Aided Hyper Inference)

### SAHI Configuration

* Image sliced into overlapping **640 × 640** windows
* Independent inference on each slice
* Predictions merged via Non‑Maximum Suppression (NMS)

This approach significantly improves detection of small rooftop panels in high‑resolution satellite imagery.

---

## 10. Geospatial Verification Logic

1. **Primary Buffer (1200 sq.ft):**
   Detection is confirmed if a solar panel overlaps the primary buffer centered on the target coordinate.

2. **Secondary Buffer (2400 sq.ft):**
   If no panel is detected in the primary buffer, the search expands to a secondary buffer.

3. **Area Estimation:**
   Detected panel area (in pixels) is converted to square meters using latitude‑aware ground sampling distance (GSD).

---

## 11. Output Artifacts

### JSON Output Example

```json
{
  "sample_id": 1001,
  "lat": 12.9716,
  "lon": 77.5946,
  "has_solar": true,
  "confidence": 0.915,
  "pv_area_sqm_est": 24.5,
  "buffer_radius_sqft": 1200,
  "qc_status": "VERIFIABLE",
  "bbox_or_mask": "[...]",
  "image_metadata": {
    "source": "Google Maps Static API",
    "quality_check": "Good quality"
  }
}
```

### Visual Audit Overlay

Generated overlay images include:

* **Blue Circle:** Active verification buffer
* **Yellow Outlines:** All detected panels
* **Green Fill:** Panel triggering verification

---

## 12. Model Performance

All reported performance metrics correspond to the **trained YOLOv8-Medium model (`best.pt`) included in this repository**. This model is used directly by the pipeline during inference and is the reference model for all showcased results, visualizations, and JSON outputs.

The model was trained on a composite dataset assembled from multiple open-source rooftop PV datasets and evaluated on held-out validation samples representative of diverse roof types and satellite imaging conditions.

| Metric | Value |
|------|------|
| **F1 Score** | **0.9153** |
| Precision | 0.9533 |
| Recall | 0.8802 |
| mAP@50 | 0.9251 |

---

## 13. Ethics, Limitations & Biases

* Uses only permissible, publicly available imagery
* No personal or sensitive data stored
* Performance may degrade under:

  * Dense tree cover
  * Severe shadows
  * Stale satellite imagery

Biases across urban vs rural rooftops are documented with mitigation strategies in the model card.

---

## 14. License & Attribution

* **Code License:** MIT License
* **Imagery:** Google Maps Static API (subject to Google Terms of Service)

---

> **SolarSight** — A scalable, explainable AI system for rooftop solar detection and verification.
