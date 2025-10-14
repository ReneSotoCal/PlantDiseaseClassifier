
# AgriViision AI – Plant Disease Classification API

**AgriViision AI** is a RESTful API built with **Flask** and **APIFlask** that allows users to classify images of crop leaves to detect diseases or pests. The API is designed for integration into web or mobile applications, providing AI-powered plant health insights.

---

## 🌿 Features

* Classify crop leaves into plant-specific diseases.
* Supports multiple crop models (expandable for different plant types).
* Returns structured JSON output with plant type, disease, and confidence score.
* Ready for integration with front-end apps like Next.js or mobile clients.

---

## 🚀 Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/ReneSotoCal/PlantDiseaseClassifier.git
cd PlantDiseaseClassifier
```

### 2. Create a virtual environment

```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🖥 Running the API

```bash
python runserver.py
```

* Default host: `localhost`
* Default port: `5555`

After starting, the Swagger UI is available at:

```
http://localhost:5555/docs
```

---

## 📦 API Endpoints

### **POST /classify**

Classify an uploaded image.

**Request (multipart/form-data):**

| Parameter | Type | Description                   |
| --------- | ---- | ----------------------------- |
| file      | File | Image of crop leaf (required) |

**Response (JSON):**

```json
{
  "plant": "Apple",
  "disease": "Cedar Rust",
  "confidence": 0.8745
}
```

* `plant`: Detected crop name
* `disease`: Detected disease or "healthy"
* `confidence`: Prediction probability as float (0–1)

---

## 🧪 Testing

* Use Swagger UI (`/docs`) to test endpoints interactively.
* You can also test with `curl`:

```bash
curl -X POST "http://localhost:5555/classify" \
  -H "accept: application/json" \
  -F "file=@AppleCedarRust3.JPG;type=image/jpeg"
```

---

## ⚙️ Adding Crop-Specific Models

1. Save your trained model in `static/model/` (e.g., `tomato_model.keras`).
2. Update `views.py` to load the appropriate model based on crop classification.
3. Ensure a `classes.txt` file exists in `static/class_labels/` for label mapping.

---

## 🔧 Requirements

* Python 3.10+ (recommended)
* Flask 3.1+
* APIFlask 0.14+
* TensorFlow 2.10+
* Numpy 1.26.4+

*(See `requirements.txt` for full list.)*

---

## 🌟 Future Features

* Expand to multiple crops with separate models.
* Enable users to contribute new images for model training.
* New image validation for enhanced data collection.
* Crop health dashboard integration.
* Mobile and web client integration.
