// js/dashboard.js

window.onload = function () {

    const email = localStorage.getItem("userEmail");

    if (!email) {
        window.location.href = "login.html";
        return;
    }

    const userEl = document.getElementById("userEmail");

    if (userEl) {
        userEl.innerText = "Logged in as: " + email;
    }
};


// Logout function
function logout() {
    localStorage.removeItem("userEmail");
    window.location.href = "login.html";
}