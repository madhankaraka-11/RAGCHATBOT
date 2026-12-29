
const questionInput = document.getElementById("questionInput");
const sendBtn = document.getElementById("sendBtn");
const messages = document.getElementById("messages");

const fileInput = document.getElementById("fileInput");
const uploadBtn = document.getElementById("UploadBtn");
const documentList = document.getElementById("documentList");

function displayMessage(text, sender) {

    const messageDiv = document.createElement("div");

    messageDiv.classList.add("message", sender);
    messageDiv.textContent = text;

    messages.appendChild(messageDiv);

    messages.scrollTop = messages.scrollHeight;
}


function displayDocument(filename) {

    const documentDiv = document.createElement("div");

    documentDiv.classList.add("uploaded-document");

    documentDiv.textContent = "📄 " + filename;

    documentList.appendChild(documentDiv);
}

async function sendQuestion() {

    const question = questionInput.value.trim();

    if (question === "") {
        alert("Please enter a question!");
        return;
    }

    displayMessage(question, "user");

    questionInput.value = "";

    sendBtn.disabled = true;
    sendBtn.textContent = "...";

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/chat/ask",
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

        if (!response.ok) {
            throw new Error("Failed to get answer from backend");
        }

        const data = await response.json();

        console.log("AI response:", data);

        displayMessage(data.answer, "bot");

    } catch (error) {

        console.error("Chat error:", error);

        displayMessage(
            "Something went wrong. Please try again.",
            "bot"
        );

    } finally {

        sendBtn.disabled = false;
        sendBtn.textContent = "➤";

    }
}

sendBtn.addEventListener("click", sendQuestion);

questionInput.addEventListener("keydown", function(event) {

    if (event.key === "Enter") {
        sendQuestion();
    }

});


async function uploadDocument() {

    const file = fileInput.files[0];

    if (!file) {
        alert("Please select a PDF or TXT file!");
        return;
    }

    const formData = new FormData();

    formData.append("file", file);

    uploadBtn.disabled = true;
    uploadBtn.textContent = "Uploading...";

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/documents/upload",
            {
                method: "POST",
                body: formData
            }
        );

        const data = await response.json();

        console.log("Backend response:", data);

        if (!response.ok) {
            throw new Error(
                data.detail || "File upload failed!"
            );
        }

        if (!documentList) {
            throw new Error("documentList not found in HTML!");
        }
        documentList.innerHTML = "";
        const filename = data.filename || file.name;
        displayDocument(filename);

        alert("File uploaded successfully: " + filename);

        fileInput.value = "";

    } catch (error) {

        console.error("Upload error:", error);

        alert(error.message);

    } finally {

        uploadBtn.disabled = false;
        uploadBtn.textContent = "Upload Document";

    }
}

uploadBtn.addEventListener("click", uploadDocument);
