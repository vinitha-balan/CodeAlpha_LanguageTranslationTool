from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

# Google Colab AI Translation API
API_URL = "https://deluge-photo-awkward.ngrok-free.dev/translate"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/translate", methods=["POST"])
def translate():

    try:
        data = request.get_json()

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

        if len(text) > 500:
            return jsonify({
                "error": "Please enter text within 500 characters."
            }), 400

        payload = {
            "text": text,
            "source": source,
            "target": target
        }

        response = requests.post(
            API_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        return jsonify({
            "translated_text": result["translated_text"]
        })

    except requests.exceptions.RequestException as e:
        return jsonify({
            "error": "AI Translation Server is unavailable. Please try again."
        }), 503

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)