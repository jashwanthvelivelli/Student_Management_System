/*
File Description: Sidebar toggling, dark mode, and flash message auto-close behavior.
Project Name: Student Management System
*/
document.addEventListener("DOMContentLoaded", () => {
    const sidebar = document.getElementById("sidebar");
    const shell = document.querySelector(".app-shell");
    const sidebarToggle = document.getElementById("sidebarToggle");
    const themeToggle = document.getElementById("themeToggle");
    const savedTheme = localStorage.getItem("sms-theme");

    if (savedTheme === "dark") {
        document.body.classList.add("dark");
    }

    if (sidebarToggle && sidebar && shell) {
        sidebarToggle.addEventListener("click", () => {
            sidebar.classList.toggle("collapsed");
            shell.classList.toggle("expanded");
        });
    }

    if (themeToggle) {
        themeToggle.addEventListener("click", () => {
            document.body.classList.toggle("dark");
            localStorage.setItem("sms-theme", document.body.classList.contains("dark") ? "dark" : "light");
        });
    }

    document.querySelectorAll(".flash").forEach((flash) => {
        setTimeout(() => {
            flash.style.opacity = "0";
            flash.style.transform = "translateY(-6px)";
            setTimeout(() => flash.remove(), 300);
        }, 4200);
    });
});
