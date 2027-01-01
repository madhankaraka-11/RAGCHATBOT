const API_BASE = "http://127.0.0.1:8000";

const questionInput = document.getElementById("questionInput");
const sendBtn = document.getElementById("sendBtn");
const messages = document.getElementById("messages");
const fileInput = document.getElementById("fileInput");
const uploadBtn = document.getElementById("UploadBtn");
const dropZone = document.getElementById("dropZone");
const documentList = document.getElementById("documentList");
const historyList = document.getElementById("historyList");
const toast = document.getElementById("toast");

const documents = [];

function showToast(message) {
    toast.textContent = message;
    toast.classList.add("visible");
    window.clearTimeout(showToast.timer);
    showToast.timer = window.setTimeout(() => toast.classList.remove("visible"), 2600);
}

function displayMessage(text, sender) {
    const welcome = messages.querySelector(".welcome-state");
    if (welcome) welcome.remove();

    const message = document.createElement("div");
    message.className = `message ${sender}`;
    message.textContent = text;
    messages.appendChild(message);
    messages.scrollTop = messages.scrollHeight;
    return message;
}

function updateDocumentCount() {
    document.getElementById("documentCount").textContent = documents.length;
    document.getElementById("documentSummary").textContent =
        `${documents.length} ${documents.length === 1 ? "file" : "files"}`;
}

function renderDocuments() {
    if (!documents.length) {
        documentList.innerHTML = `
            <div class="empty-state">
                <div class="empty-icon">
                    <svg viewBox="0 0 24 24"><path d="M6 3h9l3 3v15H6zM15 3v4h4"/></svg>
                </div>
                <strong>No documents uploaded</strong>
                <p>Your uploaded files will appear here.</p>
            </div>`;
        updateDocumentCount();
        return;
    }

    documentList.innerHTML = "";
    documents.forEach((document) => {
        const row = document.createElement("div");
        row.className = "uploaded-document";
        const extension = document.name.split(".").pop().toLowerCase();
        row.innerHTML = `
            <div class="file-icon ${extension === "txt" ? "txt" : ""}">${extension === "txt" ? "TXT" : "PDF"}</div>
            <div class="file-copy">
                <strong title="${escapeHtml(document.name)}">${escapeHtml(document.name)}</strong>
                <span>${escapeHtml(document.size)} · Uploaded just now</span>
            </div>
            <span class="file-status">Ready</span>`;
        documentList.appendChild(row);
    });
    updateDocumentCount();
}

function escapeHtml(value) {
    return String(value)
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;");
}

function formatFileSize(bytes) {
    if (bytes < 1024 * 1024) return `${Math.max(1, Math.round(bytes / 1024))} KB`;
    return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

async function sendQuestion() {
    const question = questionInput.value.trim();
    if (!question) {
        questionInput.focus();
        showToast("Enter a question to continue");
        return;
    }

    displayMessage(question, "user");
    questionInput.value = "";
    questionInput.style.height = "34px";

    sendBtn.disabled = true;
    const loading = displayMessage("Thinking...", "bot loading");

    try {
        const response = await fetch(`${API_BASE}/chat/ask`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ question })
        });
        const data = await response.json();
        if (!response.ok) throw new Error(data.detail || "Unable to get an answer");

        loading.remove();
        displayMessage(data.answer, "bot");
        loadHistory();
    } catch (error) {
        loading.remove();
        displayMessage(error.message || "Something went wrong. Please try again.", "bot");
    } finally {
        sendBtn.disabled = false;
        questionInput.focus();
    }
}

async function uploadDocument() {
    const file = fileInput.files[0];
    if (!file) {
        showToast("Choose a PDF or TXT file");
        return;
    }

    const formData = new FormData();
    formData.append("file", file);
    uploadBtn.disabled = true;
    uploadBtn.textContent = "Uploading...";

    try {
        const response = await fetch(`${API_BASE}/documents/upload`, {
            method: "POST",
            body: formData
        });
        const data = await response.json();
        if (!response.ok) throw new Error(data.detail || "Upload failed");

        documents.unshift({
            name: file.name,
            size: formatFileSize(file.size)
        });
        renderDocuments();
        fileInput.value = "";
        showToast("Document uploaded successfully");
    } catch (error) {
        showToast(error.message);
    } finally {
        uploadBtn.disabled = true;
        uploadBtn.textContent = "Upload document";
    }
}

async function loadHistory() {
    try {
        const response = await fetch(`${API_BASE}/chat/history`);
        if (!response.ok) return;
        const chats = await response.json();
        if (!Array.isArray(chats) || !chats.length) return;

        historyList.innerHTML = "";
        chats.slice(0, 8).forEach((chat) => {
            const item = document.createElement("button");
            item.type = "button";
            item.className = "history-item";
            item.textContent = chat.question;
            item.title = chat.question;
            item.addEventListener("click", () => {
                displayMessage(chat.question, "user");
                displayMessage(chat.answer, "bot");
            });
            historyList.appendChild(item);
        });
    } catch (_) {
        // Keep the existing empty state if the history API is unavailable.
    }
}

sendBtn.addEventListener("click", sendQuestion);

questionInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        sendQuestion();
    }
});

questionInput.addEventListener("input", () => {
    questionInput.style.height = "34px";
    questionInput.style.height = `${Math.min(questionInput.scrollHeight, 90)}px`;
});

uploadBtn.addEventListener("click", uploadDocument);

fileInput.addEventListener("change", () => {
    const file = fileInput.files[0];
    uploadBtn.disabled = !file;
    if (file) {
        dropZone.querySelector(".drop-copy").innerHTML =
            `<strong>${escapeHtml(file.name)}</strong><span>${formatFileSize(file.size)}</span>`;
    }
});

["dragenter", "dragover"].forEach((eventName) => {
    dropZone.addEventListener(eventName, (event) => {
        event.preventDefault();
        dropZone.classList.add("dragging");
    });
});

["dragleave", "drop"].forEach((eventName) => {
    dropZone.addEventListener(eventName, () => dropZone.classList.remove("dragging"));
});

dropZone.addEventListener("drop", (event) => {
    event.preventDefault();
    const file = event.dataTransfer.files[0];
    if (!file) return;
    const allowed = /\.(pdf|txt)$/i.test(file.name);
    if (!allowed) {
        showToast("Only PDF and TXT files are supported");
        return;
    }
    if (file.size > 20 * 1024 * 1024) {
        showToast("File size must be 20 MB or less");
        return;
    }
    const transfer = new DataTransfer();
    transfer.items.add(file);
    fileInput.files = transfer.files;
    fileInput.dispatchEvent(new Event("change"));
});

document.getElementById("newChatBtn").addEventListener("click", () => {
    messages.innerHTML = `
        <div class="welcome-state">
            <div class="welcome-icon">
                <svg viewBox="0 0 24 24"><path d="m12 3 1.7 5.3L19 10l-5.3 1.7L12 17l-1.7-5.3L5 10l5.3-1.7z"/></svg>
            </div>
            <h2>How can I help you?</h2>
            <p>Ask questions about the documents in your knowledge library.</p>
            <button class="suggestion" type="button" data-question="Summarize the main topics in my documents">Summarize my documents</button>
            <button class="suggestion" type="button" data-question="What are the key findings?">Find key findings</button>
        </div>`;
    questionInput.value = "";
    bindSuggestions();
    questionInput.focus();
});

function bindSuggestions() {
    document.querySelectorAll(".suggestion").forEach((button) => {
        button.addEventListener("click", () => {
            questionInput.value = button.dataset.question;
            sendQuestion();
        });
    });
}

bindSuggestions();
loadHistory();
renderDocuments();
