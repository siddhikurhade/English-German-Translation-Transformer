from flask import Flask, request, render_template
from transformers import MarianMTModel, MarianTokenizer
import torch
import sacrebleu

app = Flask(__name__)

# Load trained model
model_path = "Helsinki-NLP/opus-mt-en-de"
model = MarianMTModel.from_pretrained(model_path)
tokenizer = MarianTokenizer.from_pretrained(model_path)
device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)
model.eval()

# Translation function
def translate(text):
    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=128
    ).to(device)
    with torch.no_grad():
        outputs = model.generate(**inputs, max_length=128)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)

# BLEU evaluation function (optional)
def evaluate_bleu(dataset):
    model.eval()
    predictions = []
    references = []
    for example in dataset.select(range(500)):
        input_text = example["translation"]["en"]
        target_text = example["translation"]["de"]

        inputs = tokenizer(
            input_text,
            return_tensors="pt",
            truncation=True,
            max_length=128
        ).to(device)

        with torch.no_grad():
            outputs = model.generate(**inputs, max_length=128)

        pred = tokenizer.decode(outputs[0], skip_special_tokens=True)
        predictions.append(pred)
        references.append([target_text])

    bleu = sacrebleu.corpus_bleu(predictions, references)
    return bleu.score

# Flask routes
@app.route("/", methods=["GET", "POST"])
def home():
    translation = ""
    if request.method == "POST":
        english_text = request.form["english_text"]
        translation = translate(english_text)
    return render_template("index.html", translation=translation)

if __name__ == "__main__":
    app.run(debug=True)