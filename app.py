from flask import Flask, render_template, request, jsonify
from utils.segmenter import segment_text
from utils.prompt_engineer import generate_prompt
from utils.image_generator import generate_image

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()
    text = data["text"]
    style = data.get("style", "cinematic digital art")

    segments = segment_text(text)

    storyboard = []

    for seg in segments:
        prompt = generate_prompt(seg, style)
        image_path = generate_image(prompt)

        storyboard.append({
            "text": seg,
            "image": image_path
        })

    return jsonify(storyboard)

if __name__ == "__main__":
    app.run(debug=True)