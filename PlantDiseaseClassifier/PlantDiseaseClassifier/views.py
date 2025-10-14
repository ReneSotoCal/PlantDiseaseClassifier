"""
Routes and views for the flask application.
"""
import os
import io
from PlantDiseaseClassifier import app
from apiflask import Schema
from apiflask.fields import String, File
from werkzeug.datastructures import FileStorage
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.utils import load_img
from tensorflow.keras.preprocessing.image import img_to_array

    #-----------------SCHEMAS-----------------
class FileInputSchema(Schema):
    file = File(required=True)

class PredictionOutputSchema(Schema):
    plant = String(required=True)
    disease = String(required=True)
    confidence = String(required=True)

    #-----------------LOAD MODEL-----------------
model_path = os.path.join(app.root_path,'static' , 'model', 'plant_model_0.keras')
model = load_model(model_path)


    #-----------------ROUTES-----------------
@app.post('/classify')
@app.input(FileInputSchema, location='files')
@app.output(PredictionOutputSchema, 200)
def classify(files_data):    
    print("Classifying image...")
    try:
        file: FileStorage = files_data["file"]  # or data.file

        img_size = (224,224)

        # Preprocess the image
        image_folder = os.path.join(app.root_path, 'static', 'test_images')
        label_path = os.path.join(app.root_path, 'static', 'class_labels', "classes.txt")
        class_labels = load_labels(label_path)
    
        img = load_img(io.BytesIO(file.stream.read()), target_size=img_size)
        img_array = img_to_array(img)
        normalized_img = img_array/255.0

        predictions = model.predict(np.expand_dims(normalized_img, axis=0))
        predicted_index = np.argmax(predictions[0])
        predicted_label = class_labels[predicted_index]
        predicted_plant = predicted_label[0]
        predicted_disease = predicted_label[1]
    
        prob = (predictions[0][predicted_index])
    
        return {  
            'plant' : predicted_plant,
            'disease' : predicted_disease,
            'confidence' :  f"{prob:.2%}"
            }

    except Exception as e:
        import traceback
        print("ERROR:", e)
        print(traceback.format_exc())
        return {"error": str(e)}, 500

def load_labels(path):
    labels = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            
            plant, disease = line.split("___", 1)
            plant = plant.replace("_", " ").strip()
            disease = disease.replace("_", " ").strip()
            labels.append((plant, disease))
    return labels