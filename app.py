
from flask import Flask, render_template, request, jsonify
from urllib.parse import urlparse

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/profile", methods=["POST"])
def profile():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON data"}), 400

    name = data.get("name", "")
    bio = data.get("bio", "")
    image = data.get("image", "")

    if not all(isinstance(x, str) for x in [name, bio, image]):
        return jsonify({"error": "Invalid input"}), 400

    name = name.strip()
    bio = bio.strip()
    image = image.strip()

    if not name or not bio or not image:
        return jsonify({"error": "All fields are required"}), 400

    if len(bio) > 300:
        return jsonify({"error": "Bio must not exceed 300 characters"}), 400

    parsed_url = urlparse(image)

    if parsed_url.scheme != "https" or not parsed_url.hostname:
        return jsonify({"error": "Image URL must start with https://"}), 400

    return jsonify({
        "name": name,
        "bio": bio,
        "image": image
    })


if __name__ == "__main__":
    app.run(debug=True)
