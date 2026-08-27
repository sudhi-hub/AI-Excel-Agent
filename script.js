// ==========================================
// UNIVERSAL EXCEL AI AGENT
// ==========================================

const BACKEND_URL = "http://127.0.0.1:8001";


// ==========================================
// FILE SELECTION
// ==========================================

const fileInput = document.getElementById("fileInput");
const selectedFile = document.getElementById("selectedFile");
const uploadStatus = document.getElementById("uploadStatus");


fileInput.addEventListener("change", function () {

    if (fileInput.files.length === 0) {

        selectedFile.textContent = "No file selected";

        return;
    }

    const file = fileInput.files[0];

    selectedFile.textContent = "Selected: " + file.name;

    uploadStatus.textContent = "";

});


// ==========================================
// UPLOAD EXCEL
// ==========================================

async function uploadExcel() {

    const file = fileInput.files[0];


    // No file selected
    if (!file) {

        uploadStatus.textContent =
            "❌ Please select an Excel file first.";

        uploadStatus.style.color = "red";

        return;
    }


    // Check extension
    const allowedExtensions = [
        ".xlsx",
        ".xls",
        ".xlsm",
        ".xltx",
        ".xltm"
    ];

    const fileName = file.name.toLowerCase();

    const validFile = allowedExtensions.some(
        extension => fileName.endsWith(extension)
    );


    if (!validFile) {

        uploadStatus.textContent =
            "❌ Please select a valid Excel file.";

        uploadStatus.style.color = "red";

        return;
    }


    uploadStatus.textContent = "⏳ Uploading...";

    uploadStatus.style.color = "#2563eb";


    // Create FormData
    const formData = new FormData();

    formData.append("file", file);


    try {

        const response = await fetch(
            BACKEND_URL + "/upload",
            {
                method: "POST",
                body: formData
            }
        );


        const result = await response.json();


        if (!response.ok) {

            throw new Error(
                result.detail || "Upload failed"
            );
        }


        // SUCCESS
        uploadStatus.textContent =
            "✅ " +
            (result.message ||
            "Excel uploaded successfully!");

        uploadStatus.style.color = "green";


        console.log(
            "Upload successful:",
            result
        );

    }

    catch (error) {

        console.error(
            "Upload error:",
            error
        );


        uploadStatus.textContent =
            "❌ Upload failed: " +
            error.message;

        uploadStatus.style.color = "red";
    }

}



// ==========================================
// SET SAMPLE QUESTION
// ==========================================

function setQuestion(question) {

    document.getElementById("question").value =
        question;

}



// ==========================================
// ASK AI
// ==========================================

async function askAI() {
    const questionBox = document.getElementById("question");
    const question = questionBox.value.trim();

    if (!question) {
        alert("Please enter a question.");
        return;
    }

    try {
        const response = await fetch("http://127.0.0.1:8001/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        });

        const result = await response.json();

        console.log("Backend response:", result);

        if (!response.ok) {
            throw new Error(
                result.detail || result.message || "Backend error"
            );
        }

        let answer = result.answer;

        if (!answer && result.data) {
            answer = JSON.stringify(result.data, null, 2);
        }

        if (!answer) {
            answer = "No answer received from the backend.";
        }

        alert(answer);

    } catch (error) {
        console.error("Ask AI error:", error);
        alert("Could not connect to the backend. Make sure FastAPI is running on port 8001.");
    }
}
    


    answerBox.innerHTML =
        "<p>⏳ Analyzing your Excel data...</p>";


    try {

        const response = await fetch(
            BACKEND_URL + "/ask",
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


        const result = await response.json();


        if (!response.ok) {

            throw new Error(
                result.detail || "Unable to get answer"
            );
        }


        // Display answer
        answerBox.innerHTML = `
            <div class="answer-box">
                <h3>🤖 AI Answer</h3>
                <p>${escapeHtml(result.answer || "No answer received.")}</p>
            </div>
        `;


        console.log(
            "AI response:",
            result
        );

    }

    catch (error) {

        console.error(
            "Ask AI error:",
            error
        );


        answerBox.innerHTML = `
            <div class="answer-box error">
                ❌ Could not connect to the backend.
                <br><br>
                ${escapeHtml(error.message)}
            </div>
        `;
    }

}



// ==========================================
// SECURITY
// ==========================================

function escapeHtml(text) {

    const div =
        document.createElement("div");

    div.textContent = text;

    return div.innerHTML;
}
// Excel file upload
const fileInput = document.getElementById("fileInput");
const selectedFile = document.getElementById("selectedFile");
const uploadStatus = document.getElementById("uploadStatus");

if (fileInput) {
    fileInput.addEventListener("change", function () {
        if (this.files.length > 0) {
            selectedFile.textContent = this.files[0].name;
            uploadStatus.textContent = "";
        } else {
            selectedFile.textContent = "No file selected";
        }
    });
}

async function uploadExcel() {
    const file = fileInput.files[0];

    if (!file) {
        uploadStatus.textContent = "Please choose an Excel file first.";
        return;
    }

    const formData = new FormData();

    // IMPORTANT: backend expects the field name "file"
    formData.append("file", file);

    uploadStatus.textContent = "Uploading...";

    try {
        const response = await fetch("http://127.0.0.1:8001/upload", {
            method: "POST",
            body: formData
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(
                result.detail || result.message || "Upload failed"
            );
        }

        uploadStatus.textContent = "Excel uploaded successfully!";
        console.log("Upload result:", result);

    } catch (error) {
        console.error("Upload error:", error);
        uploadStatus.textContent = "Upload failed: " + error.message;
    }
}