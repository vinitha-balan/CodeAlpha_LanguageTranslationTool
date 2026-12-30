
from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

GOOGLE_TRANSLATE_URL = "https://translate.googleapis.com/translate_a/single"

SUPPORTED_LANGUAGES = {
    "auto", "en", "ta", "hi", "te", "ml", "kn",
    "fr", "de", "es", "ja", "ko", "zh-CN"
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/translate", methods=["POST"])
def translate():
    try:
        data = request.get_json(silent=True) or {}

        text = data.get("text", "").strip()
        source = data.get("source", "auto")
        target = data.get("target", "ta")

        if not text:
            return jsonify({"error": "Please enter text."}), 400

        if source not in SUPPORTED_LANGUAGES:
            return jsonify({"error": "Invalid source language."}), 400

        if target not in SUPPORTED_LANGUAGES or target == "auto":
            return jsonify({"error": "Invalid target language."}), 400

        if source == target:
            return jsonify({"error": "Please select different languages."}), 400

        if len(text) > 5000:
            return jsonify({"error": "Please enter text within 5000 characters."}), 400

        params = {
            "client": "gtx",
            "sl": source,
            "tl": target,
            "dt": "t",
            "q": text
        }

        response = requests.get(
            GOOGLE_TRANSLATE_URL,
            params=params,
            timeout=30,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        if response.status_code == 429:
            return jsonify({
                "error": "Translation service is temporarily busy. Please try again later."
            }), 503

        response.raise_for_status()
        result = response.json()

        translated_text = "".join(
            segment[0]
            for segment in result[0]
            if segment and segment[0]
        )

        if not translated_text:
            return jsonify({
                "error": "Translation was not returned. Please try again."
            }), 502

        return jsonify({
            "translated_text": translated_text
        })

    except requests.exceptions.RequestException as e:
        print("GOOGLE TRANSLATE ERROR:", repr(e))
        return jsonify({
            "error": "Translation service is unavailable. Please try again."
        }), 503

    except Exception as e:
        print("GENERAL ERROR:", repr(e))
        return jsonify({
            "error": "Something went wrong. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(debug=False)
