const API_URL = "http://127.0.0.1:8000/chat";

const chatContainer = document.getElementById("chat-container");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");

// Add a new message to the chat window
function addMessage(role, content) {
  const msgDiv = document.createElement("div");
  msgDiv.classList.add("message", role);
  msgDiv.innerHTML = content;
  chatContainer.appendChild(msgDiv);
  chatContainer.scrollTop = chatContainer.scrollHeight;
}

// Send message to FastAPI backend
async function sendMessage() {
  const message = userInput.value.trim();
  if (!message) return;

  addMessage("user", message);
  userInput.value = "";

  try {
    const payload = {
      user_id: "demo_user",
      message: message,
    };

    const response = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    if (!response.ok) throw new Error("Network response was not ok");

    const data = await response.json();
    const reply = `<b>(${data.agent_used})</b>: ${data.response}`;
    addMessage("assistant", reply);
  } catch (error) {
    console.error(error);
    addMessage(
      "assistant",
      "⚠️ Sorry, I couldn’t reach the backend service. Please check if FastAPI is running."
    );
  }
}

// Event listeners
sendBtn.addEventListener("click", sendMessage);
userInput.addEventListener("keypress", (e) => {
  if (e.key === "Enter") sendMessage();
});
