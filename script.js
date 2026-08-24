const API_URL = "";


const fileInput = document.getElementById("fileInput");
const uploadButton = document.getElementById("uploadButton");
const uploadStatus = document.getElementById("uploadStatus");

const questionInput = document.getElementById("questionInput");
const askButton = document.getElementById("askButton");

const answerBox = document.getElementById("answer");


uploadButton.addEventListener("click", async () => {

    const file = fileInput.files[0];

    if (!file) {
        uploadStatus.textContent = "Please select a PDF or TXT file.";
        return;
    }

    const formData = new FormData();

    formData.append("file", file);

    uploadStatus.textContent = "Uploading and processing...";

    try {

        const response = await fetch(
            `${API_URL}/upload`,
            {
                method: "POST",
                body: formData
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Upload failed.");
        }

        uploadStatus.textContent =
            `Uploaded successfully: ${data.filename} | ` +
            `Chunks: ${data.chunks}`;

    } catch (error) {

        uploadStatus.textContent =
            `Error: ${error.message}`;

    }

});


askButton.addEventListener("click", async () => {

    const question = questionInput.value.trim();

    if (!question) {
        answerBox.textContent =
            "Please enter a question.";

        return;
    }

    answerBox.textContent =
        "Searching document and generating answer...";

    try {

        const response = await fetch(
            `${API_URL}/ask`,
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    question: question
                })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Question failed.");
        }

        answerBox.textContent =
            data.answer;

    } catch (error) {

        answerBox.textContent =
            `Error: ${error.message}`;

    }

});