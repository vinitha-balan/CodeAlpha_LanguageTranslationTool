// Get HTML Elements
const inputText = document.getElementById("inputText");
const outputText = document.getElementById("outputText");

const sourceLanguage = document.getElementById("sourceLanguage");
const targetLanguage = document.getElementById("targetLanguage");

const translateButton = document.getElementById("translateButton");
const copyButton = document.getElementById("copyButton");
const speakButton = document.getElementById("speakButton");
const swapButton = document.getElementById("swapButton");

const statusMessage = document.getElementById("statusMessage");


// Translation Function
translateButton.addEventListener("click", async function () {

    const text = inputText.value.trim();

    if (text === "") {
        statusMessage.textContent = "Please enter some text!";
        statusMessage.style.color = "red";
        return;
    }

    if (sourceLanguage.value === targetLanguage.value) {
        statusMessage.textContent = "Please select different languages.";
        statusMessage.style.color = "red";
        return;
    }

    translateButton.disabled = true;
    translateButton.textContent = "Translating...";

    statusMessage.textContent = "Please wait...";
    statusMessage.style.color = "blue";

    try {

        const response = await fetch("/translate", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                text: text,

                source: sourceLanguage.value,

                target: targetLanguage.value

            })

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Translation failed.");
        }

        outputText.value = data.translated_text;

        statusMessage.textContent = "Translation completed successfully!";
        statusMessage.style.color = "green";

    }

    catch (error) {

        statusMessage.textContent = error.message;
        statusMessage.style.color = "red";

    }

    finally {

        translateButton.disabled = false;
        translateButton.textContent = "Translate Now →";

    }

});


// Copy Translation
copyButton.addEventListener("click", async function () {

    const translatedText = outputText.value;

    if (translatedText.trim() === "") {

        statusMessage.textContent = "No translation to copy!";
        statusMessage.style.color = "red";
        return;

    }

    try {

        await navigator.clipboard.writeText(translatedText);

        statusMessage.textContent = "Translation copied!";
        statusMessage.style.color = "green";

    }

    catch (error) {

        statusMessage.textContent = "Unable to copy text.";
        statusMessage.style.color = "red";

    }

});


// Text To Speech
speakButton.addEventListener("click", function () {

    const text = outputText.value;

    if (text.trim() === "") {

        statusMessage.textContent = "No text available to speak!";
        statusMessage.style.color = "red";
        return;

    }

    window.speechSynthesis.cancel();

    const speech = new SpeechSynthesisUtterance(text);

    speech.lang = targetLanguage.value;

    speech.rate = 1;

    window.speechSynthesis.speak(speech);

});


// Swap Languages
swapButton.addEventListener("click", function () {

    if (sourceLanguage.value === "auto") {

        statusMessage.textContent =
            "Select a source language before swapping.";

        statusMessage.style.color = "red";
        return;

    }

    const temporaryLanguage = sourceLanguage.value;

    sourceLanguage.value = targetLanguage.value;

    targetLanguage.value = temporaryLanguage;

    const temporaryText = inputText.value;

    inputText.value = outputText.value;

    outputText.value = temporaryText;

    statusMessage.textContent = "Languages swapped!";
    statusMessage.style.color = "green";

});
