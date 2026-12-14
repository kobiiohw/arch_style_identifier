# Architectural Style Identifier

This app was created to be able to identify styles of architecture at a glance. Take a picture or upload a file and it will tell you the likelihood of the style. 

## How to run it

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
flask --app app run --port 5001
```

Then open http://127.0.0.1:5001

## The model

- CLIP (`openai/clip-vit-base-patch32`), created by OpenAI allows for Image comparison using publicly available photos and captions, as well as established databases.
- This model uses Zero-shot making a pretrained model adapt without extra training.
- I use the model here by breaking down building categories into different styles, Gothic, modernist, classicist, etc.
- Limitations: There may be discrepancies in more niche styles like functionalist, or nordic-classissism for example.

## The data

- (`Jonathandav/facade-styles`) is used as a reference point with 20 architectural styles. all photos were AI generated, allthough that hasent affecte the test uploads negatively.

## How I built it

- tested the model alone in `test_model.py`,
  then the Flask app, then CSS, then the image preview, then phone upload
- Problems hit
  - missing test image
  - indent errors
  - missing .decode after .encode
  -git hub push

## Features

- Upload a photo or take one with a phone camera
- See the image with the top 3 styles and confidence bars

  Claude helped lay out read.me template
