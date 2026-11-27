const chatForm = document.getElementById("chatForm");
const userInput = document.getElementById("userInput");
const chatBox = document.getElementById("chatBox");
const sendBtn = document.getElementById("sendBtn");
const clearBtn = document.getElementById("clearBtn");
const chips = document.querySelectorAll(".chip");

const WELCOME_TEXT =
  "Hello! Ask me for menu recommendations based on meal time, preferences, budget, or dietary needs.";

// Backend API endpoint where Gemini + custom dataset retrieval runs.
// Ask your backend teammate for the exact host/port and route (e.g., http://127.0.0.1:8000/chat or /api/chat).
const BACKEND_API_URL = "http://127.0.0.1:8000/api/chat";

function normalizeQuery(rawText) {
  return rawText.replace(/\s+/g, " ").trim();
}

function appendMessage(senderLabel, text, type) {
  const wrapper = document.createElement("div");
  wrapper.className = `message ${type === "user" ? "user-message" : "bot-message"}`;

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

async function fetchMenuRecommendation(query) {
  const response = await fetch(BACKEND_API_URL, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message: query, question: query }),
  });

  if (!response.ok) {
    throw new Error(`Backend returned HTTP ${response.status}`);
  }

  const data = await response.json();
  return (
    data.reply ||
    data.response ||
    data.answer ||
    "No menu recommendation was returned by the backend."
  );
}

async function handleSend(queryText) {
  const cleaned = normalizeQuery(queryText);
  if (!cleaned) return;

  appendMessage("You", cleaned, "user");
  userInput.value = "";
  userInput.disabled = true;
  sendBtn.disabled = true;

  const loadingBubble = appendMessage("Menu Assistant", "Generating menu recommendations...", "bot");

  try {
    const reply = await fetchMenuRecommendation(cleaned);
    loadingBubble.textContent = reply;
  } catch (error) {
    loadingBubble.textContent =
      `Could not reach the backend Gemini API service (${error.message}). Make sure the backend server is running and the endpoint URL matches.`;
  } finally {
    userInput.disabled = false;
    sendBtn.disabled = false;
    userInput.focus();
    chatBox.scrollTop = chatBox.scrollHeight;
  }
}

chatForm.addEventListener("submit", (event) => {
  event.preventDefault();
  handleSend(userInput.value);
});

chips.forEach((chip) => {
  chip.addEventListener("click", () => {
    const promptText = chip.getAttribute("data-prompt") || "";
    handleSend(promptText);
  });
});

clearBtn.addEventListener("click", () => {
  chatBox.innerHTML = "";
  appendMessage("Menu Assistant", WELCOME_TEXT, "bot");
});
