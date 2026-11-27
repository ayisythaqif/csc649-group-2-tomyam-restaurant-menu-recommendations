
// ==========================================
// DOM ELEMENTS
// ==========================================

const chatForm = document.getElementById("chatForm");
const userInput = document.getElementById("userInput");
const chatBox = document.getElementById("chatBox");
const sendBtn = document.getElementById("sendBtn");
const clearBtn = document.getElementById("clearBtn");
const chips = document.querySelectorAll(".chip");
const apiStatus = document.getElementById("apiStatus");

// ==========================================
// BACKEND API CONFIGURATION
// ==========================================

const BACKEND_API_URL = "http://127.0.0.1:8000/chat";
const MENU_API_URL = "http://127.0.0.1:8000/menu";

const WELCOME_TEXT =
    "Hello! Ask me for menu recommendations based on meal time, preferences, budget, or dietary needs.";


// ==========================================
// DISPLAY CHAT MESSAGES
// ==========================================

function appendMessage(senderLabel, text, type) {

    const wrapper = document.createElement("div");

    wrapper.className =
        `message ${type === "user" ? "user-message" : "bot-message"}`;

    const roleEl = document.createElement("div");
    roleEl.className = "role";
    roleEl.textContent = senderLabel;

    const bubbleEl = document.createElement("div");
    bubbleEl.className = "bubble";
    bubbleEl.textContent = text;

    wrapper.appendChild(roleEl);
    wrapper.appendChild(bubbleEl);

    chatBox.appendChild(wrapper);

    chatBox.scrollTop = chatBox.scrollHeight;

    return bubbleEl;
}


// ==========================================
// SEND MESSAGE TO FASTAPI BACKEND
// ==========================================

async function fetchMenuRecommendation(query) {

    const response = await fetch(BACKEND_API_URL, {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            message: query
        })

    });

    if (!response.ok) {
        throw new Error(`Backend returned HTTP ${response.status}`);
    }

    const data = await response.json();

    return (
        data.reply ||
        data.response ||
        data.answer ||
        "No response received from chatbot."
    );
}


// ==========================================
// HANDLE USER MESSAGE
// ==========================================

async function handleSend(queryText) {

    const cleaned = queryText.trim();

    if (!cleaned) return;

    // Display user message
    appendMessage("You", cleaned, "user");

    userInput.value = "";

    userInput.disabled = true;
    sendBtn.disabled = true;

    // Loading message
    const loadingBubble = appendMessage(
        "Menu Assistant",
        "Generating menu recommendations...",
        "bot"
    );

    try {

        // Send question to backend
        const reply = await fetchMenuRecommendation(cleaned);

        // Display backend response
        loadingBubble.textContent = reply;

    } catch (error) {

        console.error("Chatbot connection error:", error);

        loadingBubble.textContent =
            "Unable to connect to the chatbot backend. Please check whether the server is running.";

    } finally {

        userInput.disabled = false;
        sendBtn.disabled = false;

        userInput.focus();

        chatBox.scrollTop = chatBox.scrollHeight;
    }
}


// ==========================================
// LOAD RESTAURANT MENU FROM BACKEND
// ==========================================

async function loadMenu() {

    try {

        const response = await fetch(MENU_API_URL);

        if (!response.ok) {
            throw new Error(`Menu API returned HTTP ${response.status}`);
        }

        const menu = await response.json();

        console.log("Restaurant menu loaded:", menu);

        return menu;

    } catch (error) {

        console.error("Unable to load restaurant menu:", error);

        return [];
    }
}


// ==========================================
// CHECK BACKEND CONNECTION
// ==========================================

async function checkBackend() {

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/health"
        );

        if (!response.ok) {
            throw new Error("Backend health check failed");
        }

        if (apiStatus) {
            apiStatus.textContent = "Backend Status: Connected";
        }

        console.log("Backend connected successfully!");

    } catch (error) {

        if (apiStatus) {
            apiStatus.textContent = "Backend Status: Disconnected";
        }

        console.error("Backend connection failed:", error);
    }
}


// ==========================================
// CHAT FORM SUBMISSION
// ==========================================

chatForm.addEventListener("submit", (event) => {

    event.preventDefault();

    handleSend(userInput.value);

});


// ==========================================
// QUICK PROMPT BUTTONS
// ==========================================

chips.forEach((chip) => {

    chip.addEventListener("click", () => {

        const promptText =
            chip.getAttribute("data-prompt") || "";

        handleSend(promptText);

    });

});


// ==========================================
// CLEAR CHAT
// ==========================================

clearBtn.addEventListener("click", () => {

    chatBox.innerHTML = "";

    appendMessage(
        "Menu Assistant",
        WELCOME_TEXT,
        "bot"
    );

});


// ==========================================
// INITIALIZE FRONTEND
// ==========================================

checkBackend();
loadMenu();
