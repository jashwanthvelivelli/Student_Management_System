/*
File Description: Client-side search filtering for the visible student table rows.
Project Name: Student Management System
*/
document.addEventListener("DOMContentLoaded", () => {
    const searchInput = document.getElementById("studentSearch");
    const table = document.getElementById("studentsTable");
    if (!searchInput || !table) return;

    searchInput.addEventListener("input", () => {
        const query = searchInput.value.toLowerCase();
        table.querySelectorAll("tbody tr").forEach((row) => {
            row.style.display = row.textContent.toLowerCase().includes(query) ? "" : "none";
        });
    });
});
