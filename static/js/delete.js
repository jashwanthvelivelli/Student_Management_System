/*
File Description: Delete confirmation behavior for student removal forms.
Project Name: Student Management System
*/
document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".delete-form").forEach((form) => {
        form.addEventListener("submit", (event) => {
            if (!confirm("Delete this student record permanently?")) {
                event.preventDefault();
            }
        });
    });
});
