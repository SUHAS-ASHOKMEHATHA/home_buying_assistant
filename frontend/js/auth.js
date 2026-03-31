// js/auth.js

async function login() {

    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;
    const msg = document.getElementById("message");

    try {
        const data = await apiRequest("/user/login", "POST", { email, password });

        msg.innerText = data.message || data.error;

        if (data.message === "Login successful") {
            localStorage.setItem("userEmail", email);
            window.location.href = "dashboard.html";
        }

    } catch {
        msg.innerText = "Login failed.";
    }
}


async function register() {

    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;
    const msg = document.getElementById("message");

    try {
        const data = await apiRequest("/user/register", "POST", { email, password });

        msg.innerText = data.message || data.error;

        if (data.message === "User registered successfully") {
            window.location.href = "login.html";
        }

    } catch {
        msg.innerText = "Registration failed.";
    }
}