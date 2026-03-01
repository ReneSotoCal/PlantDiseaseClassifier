# PlantDiseaseClassifier

PlantDiseaseClassifier is a Flask-based image classification API that predicts crop leaf diseases from uploaded images using a trained TensorFlow/Keras model. The project packages model inference behind a clean HTTP endpoint and includes OpenAPI-powered interactive documentation for quick testing and integration.

## Project Overview

This repository demonstrates an end-to-end applied machine learning backend workflow:

- serving a deep learning model through a web API,
- preprocessing user-uploaded images for inference,
- mapping model outputs to human-readable plant and disease labels,
- returning standardized prediction results for client applications.

The API is configured with CORS support and is suitable for integration with web dashboards, mobile apps, or data collection tools focused on plant health monitoring.

## Key Features

- **REST API for inference** via `POST /classify`.
- **Interactive API docs** provided by APIFlask at `/docs`.
- **TensorFlow/Keras model loading** at application startup.
- **Image preprocessing pipeline** (resize, array conversion, normalization).
- **Class label decoding** from `classes.txt` into plant and disease names.
- **Structured JSON response** including predicted plant, disease, and confidence.

## Tech Stack

- **Backend:** Flask, APIFlask
- **ML Inference:** TensorFlow, Keras, NumPy
- **Runtime:** Python 3.10+

## Repository Structure

```text
PlantDiseaseClassifier/
├── README.md
├── PlantDiseaseClassifier.sln
└── PlantDiseaseClassifier/
    ├── requirements.txt
    ├── runserver.py
    └── PlantDiseaseClassifier/
        ├── __init__.py
        ├── views.py
        └── static/
            ├── class_labels/
            │   └── classes.txt
            ├── model/
            │   └── plant_model_0.keras
            └── test_images/
```

## How It Works

1. A client uploads an image file to `POST /classify`.
2. The API reads and resizes the image to **224 × 224**.
3. Pixel values are normalized (`/255.0`) and passed to the loaded Keras model.
4. The highest-confidence class index is selected.
5. The index is mapped to `(plant, disease)` labels from `classes.txt`.
6. The API returns prediction metadata as JSON.

## Getting Started

### 1) Clone the repository

```bash
git clone <your-repo-url>
cd PlantDiseaseClassifier
```

### 2) Create and activate a virtual environment

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

### 3) Install dependencies

```bash
pip install -r PlantDiseaseClassifier/requirements.txt
```

### 4) Run the API

```bash
python PlantDiseaseClassifier/runserver.py
```

Default runtime settings:

- **Host:** `localhost`
- **Port:** `5555`

Interactive docs:

- `http://localhost:5555/docs`

## API Reference

### `POST /classify`

Classifies a plant-leaf image and returns the predicted plant, disease, and confidence.

**Request**

- Content type: `multipart/form-data`
- Field: `file` (required)

**Example cURL**

```bash
curl -X POST "http://localhost:5555/classify" \
  -H "accept: application/json" \
  -F "file=@PlantDiseaseClassifier/PlantDiseaseClassifier/static/test_images/AppleCedarRust1.JPG;type=image/jpeg"
```

**Example Response**

```json
{
  "plant": "Apple",
  "disease": "Cedar apple rust",
  "confidence": "98.34%"
}
```

## Model and Labels

- The API currently loads model weights from:
  - `PlantDiseaseClassifier/PlantDiseaseClassifier/static/model/plant_model_0.keras`
- Class names are read from:
  - `PlantDiseaseClassifier/PlantDiseaseClassifier/static/class_labels/classes.txt`

If you retrain or replace the model, ensure label ordering in `classes.txt` matches the model output index order.

## Development Notes

- The app instance and API metadata are configured in `__init__.py`.
- Routes and inference logic are implemented in `views.py`.
- The development entry point is `runserver.py`.

## Potential Next Improvements

- Add request validation for file type and max upload size.
- Return top-k predictions for richer UI experiences.
- Introduce unit/integration tests for inference endpoint behavior.
- Add model versioning and health-check endpoints.
- Containerize with Docker for consistent deployment.

---

If you built this project as part of your AI/ML portfolio: great work—this is a strong example of deploying machine learning into a practical API workflow.
