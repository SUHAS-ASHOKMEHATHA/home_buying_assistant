// ==============================
// 🤖 CHATBOT JS (UPGRADED)
// ==============================

// 🔐 Unique session per user (persists in browser)
let sessionId = localStorage.getItem("chat_session");

if (!sessionId) {
    sessionId = "session_" + Date.now();
    localStorage.setItem("chat_session", sessionId);
}


// ==============================
// 🧠 SEND MESSAGE
// ==============================
async function sendMessage() {

    const input = document.getElementById("message");
    const chatbox = document.getElementById("chatbox");

    const message = input.value.trim();
    if (!message) return;

    // ✅ Show user message (safe)
    appendMessage(message, "user-msg");

    input.value = "";

    // ⏳ Typing indicator
    const typingId = appendMessage("Typing...", "bot-msg");

    try {

        const res = await fetch("/api/chat/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message,
                session_id: sessionId   // ✅ important
            })
        });

        const contentType = res.headers.get("content-type");

        let data;

        if (contentType && contentType.includes("application/json")) {
            data = await res.json();
        } else {
            const text = await res.text();
            console.error("Non-JSON response:", text);

            updateMessage(typingId, "⚠️ Server returned invalid response");
            return;
        }

        console.log("CHAT RESPONSE:", data);

        // ✅ Extract reply safely
        let reply = "No response from server";

        if (data?.data?.reply) {
            reply = data.data.reply;
        } else if (data?.error) {
            reply = data.error;
        } else if (data?.message) {
            reply = data.message;
        }

        // 🎨 Format response (bullets, line breaks)
        reply = formatReply(reply);

        updateMessage(typingId, reply);

    } catch (err) {
        console.error("Fetch Error:", err);

        updateMessage(typingId, "⚠️ Server connection error");
    }
}


// ==============================
// 🧩 APPEND MESSAGE
// ==============================
function appendMessage(text, className) {
    const chatbox = document.getElementById("chatbox");

    const div = document.createElement("div");
    div.className = className;

    // Prevent HTML injection
    div.textContent = text;

    chatbox.appendChild(div);
    chatbox.scrollTop = chatbox.scrollHeight;

    return div; // return element for update
}


// ==============================
// 🔄 UPDATE MESSAGE (Typing → Reply)
// ==============================
function updateMessage(element, newText) {
    element.innerHTML = newText; // allow formatted HTML
}


// ==============================
// 🎨 FORMAT AI RESPONSE
// ==============================
function formatReply(text) {

    // Convert bullet points
    text = text.replace(/\n\* /g, "<br>• ");
    text = text.replace(/\n- /g, "<br>• ");

    // Convert line breaks
    text = text.replace(/\n/g, "<br>");

    return text;
}


// ==============================
// ⌨️ ENTER KEY SUPPORT
// ==============================
document.getElementById("message").addEventListener("keypress", function(e) {
    if (e.key === "Enter") {
        sendMessage();
    }
});