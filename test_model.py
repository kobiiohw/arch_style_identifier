from transformers import pipeline

classifier = pipeline(
    "zero-shot-image-classification",
    model="openai/clip-vit-base-patch32"
)

labels = [
    "Gothic architecture",
    "Brutalist architecture",
    "Modernist architecture",
    "Art Deco architecture",
    "Victorian architecture",
    "Classical architecture",
]

results = classifier("church.jpg", candidate_labels=labels)

for r in results:
    print(r["label"], round(r["score"] * 100, 1), "%")