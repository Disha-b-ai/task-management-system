console.log("main.js loaded");

function getToken() {
    return localStorage.getItem("token");
}

function logout() {
    localStorage.removeItem("token");
    window.location.href = "/";
}

function protectPage() {
    if (!getToken()) {
        window.location.href = "/";
    }
}
