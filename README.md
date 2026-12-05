AI Language Translation Tool

Project Overview

The AI Language Translation Tool is a web-based application that translates text between multiple languages using an AI-powered translation model.

The application uses Facebook's NLLB-200 multilingual translation model, hosted on Google Colab, and connects it to a Flask web application through an API.

Features

- Supports 12 languages.
- AI-powered text translation.
- English to Tamil and Tamil to English translation.
- Language selection.
- Swap source and target languages.
- Copy translated text.
- Listen to translated text.
- Responsive user interface.

Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- Bootstrap 5
- Hugging Face Transformers
- NLLB-200 Model
- FastAPI
- Google Colab
- Ngrok API

Supported Languages

1. English
2. Tamil
3. Hindi
4. Telugu
5. Malayalam
6. Kannada
7. French
8. German
9. Spanish
10. Japanese
11. Korean
12. Chinese

Project Structure

CodeAlpha_LanguageTranslationTool/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js

Installation

1. Clone or download the project.
2. Open the project folder in VS Code.
3. Create a virtual environment:

python -m venv venv

4. Activate the virtual environment:

venv\Scripts\activate

5. Install dependencies:

pip install -r requirements.txt

How to Run

Start the Flask application:

python app.py

Open the browser and visit:

http://127.0.0.1:5000

Make sure the Google Colab AI model and ngrok API server are running before translating.

AI Model

Facebook NLLB-200 Distilled 600M multilingual translation model.

Internship Project

Developed as part of the CodeAlpha AI Internship.