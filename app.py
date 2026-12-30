
from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

MYMEMORY_URL = "https://api.mymemory.translated.net/get"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/translate", methods=["POST"])
def translate():
    try:
        data = request.get_json(silent=True) or {}

        text = data.get("text", "").strip()
        source = data.get("source", "en")
        target = data.get("target", "ta")

        if not text:
            return jsonify({
                "error": "Please enter text to translate."
            }), 400

        if source == target:
            return jsonify({
                "error": "Please select different languages."
            }), 400

        if len(text.encode("utf-8")) > 500:
            return jsonify({
                "error": "Please enter text within 500 bytes."
            }), 400

        params = {
            "q": text,
            "langpair": f"{source}|{target}"
        }

        response = requests.get(
            MYMEMORY_URL,
            params=params,
            timeout=30,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        response.raise_for_status()
        result = response.json()

        if result.get("responseStatus") != 200:
            error_message = result.get(
                "responseDetails",
                "Translation failed. Please try again."
            )

            print("MYMEMORY RESPONSE ERROR:", error_message)

            return jsonify({
                "error": error_message
            }), 502

        translated_text = (
            result.get("responseData", {})
            .get("translatedText", "")
        )

        if not translated_text:
            return jsonify({
                "error": "No translation was returned."
            }), 502

        return jsonify({
            "translated_text": translated_text
        })

    except requests.exceptions.RequestException as e:
        print("MYMEMORY API ERROR:", repr(e))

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
