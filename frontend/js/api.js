// js/api.js

// ==============================
// 🌐 BASE URL
// ==============================
// If using Flask static → "/api"
// If running separately → "http://127.0.0.1:5000/api"
const BASE_URL = "/api";


// ==============================
// 🔗 GENERIC API REQUEST
// ==============================
async function apiRequest(endpoint, method = "GET", body = null, isFormData = false) {

    const controller = new AbortController();
    const timeout = 10000; // 10 seconds timeout

    const options = {
        method: method,
        headers: {},
        signal: controller.signal
    };

    // ==============================
    // 🧾 HEADERS
    // ==============================
    if (!isFormData) {
        options.headers["Content-Type"] = "application/json";
    }

    // ==============================
    // 📦 BODY
    // ==============================
    if (body) {
        options.body = isFormData ? body : JSON.stringify(body);
    }

    // Timeout handling
    const timeoutId = setTimeout(() => controller.abort(), timeout);

    try {
        const response = await fetch(BASE_URL + endpoint, options);

        clearTimeout(timeoutId);

        // ==============================
        // 📥 READ RESPONSE
        // ==============================
        const text = await response.text();

        let data;

        try {
            data = JSON.parse(text);
        } catch (err) {
            console.error("❌ Invalid JSON:", text);
            throw new Error("Invalid server response");
        }

        // ==============================
        // ❗ HANDLE ERROR STATUS
        // ==============================
        if (!response.ok) {
            throw new Error(data.message || data.error || "Request failed");
        }

        return data;

    } catch (error) {

        clearTimeout(timeoutId);

        // ==============================
        // 🚨 ERROR HANDLING
        // ==============================
        if (error.name === "AbortError") {
            console.error("⏱️ Request timeout");
            throw new Error("Request timeout. Try again.");
        }

        console.error("API Error:", error.message);

        throw new Error(error.message || "Network error");
    }
}