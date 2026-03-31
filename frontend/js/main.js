// js/main.js

// Show alert message
function showMessage(elementId, message, type = "success") {

    const el = document.getElementById(elementId);

    el.innerText = message;
    el.style.color = type === "error" ? "red" : "green";
}


// Simple loading indicator
function setLoading(button, isLoading) {

    if (isLoading) {
        button.innerText = "Loading...";
        button.disabled = true;
    } else {
        button.innerText = "Submit";
        button.disabled = false;
    }
}


// Check if user logged in
function checkAuth() {
    const user = localStorage.getItem("userEmail");

    if (!user) {
        window.location.href = "login.html";
    }
}