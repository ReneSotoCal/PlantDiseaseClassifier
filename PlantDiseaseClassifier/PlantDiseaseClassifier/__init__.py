"""
The flask application package.
"""
from apiflask import APIFlask
from flask_cors import CORS

app = APIFlask(__name__, title="AgriViision AI", version="1.0.0")
CORS(app)

import PlantDiseaseClassifier.views
