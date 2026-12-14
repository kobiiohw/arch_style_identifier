from flask import Flask, render_template, request
from transformers import pipeline
from PIL import Image
import base64
from io import BytesIO
from PIL import Image, ImageOps

app = Flask(__name__)

classifier = pipeline(
    'zero-shot-image-classification',
    model = 'openai/clip-vit-base-patch32'
)

STYLES =[
    'Gothic architecture',
    'Romanesque architecture',
    'Baroque architecture',
    'Neoclassical architecture',
    'Victorian architecture',
    'Art Nouveau architecture',
    'Art Deco architecture',
    'Modernist architecture',
    'Brutalist architecture',
    'Postmodern architecture',
    'Deconstructivist architecture',
]

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/classify', methods = ['GET', 'POST'])
def classify():
    results = None
    error = None
    image_data = None
    if request.method == 'POST':
            file = request.files.get('image')
            if file and file.filename:
                image = ImageOps.exif_transpose(Image.open(file.stream)).convert("RGB")
                results = classifier(image, candidate_labels=STYLES) [:3]

                preview = image.copy()
                preview.thumbnail((700,700))
                buffer = BytesIO()
                preview.save(buffer, format = 'JPEG')
                image_data = base64.b64encode(buffer.getvalue()).decode()
            else:
                error = 'Choose image first.'
    return render_template('classify.html', results = results, error = error, image_data = image_data)