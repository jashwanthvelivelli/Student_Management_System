/*
File Description: Client-side validation, password visibility, and profile image preview.
Project Name: Student Management System
*/
document.addEventListener("DOMContentLoaded", () => {
    const passwordInput = document.getElementById("passwordInput");
    const togglePassword = document.getElementById("togglePassword");
    const imageInput = document.getElementById("profileImage");
    const imagePreview = document.getElementById("imagePreview");

    if (togglePassword && passwordInput) {
        togglePassword.addEventListener("click", () => {
            const isPassword = passwordInput.type === "password";
            passwordInput.type = isPassword ? "text" : "password";
            togglePassword.textContent = isPassword ? "Hide" : "Show";
        });
    }

    if (imageInput && imagePreview) {
        imageInput.addEventListener("change", () => {
            const file = imageInput.files[0];
            if (!file) return;
            const validTypes = ["image/png", "image/jpeg", "image/gif", "image/webp"];
            if (!validTypes.includes(file.type) || file.size > 2 * 1024 * 1024) {
                alert("Image must be png, jpg, gif, or webp and below 2 MB.");
                imageInput.value = "";
                return;
            }
            imagePreview.src = URL.createObjectURL(file);
            imagePreview.classList.add("visible");
        });
    }

    document.querySelectorAll(".student-form").forEach((form) => {
        form.addEventListener("submit", (event) => {
            let valid = true;
            form.querySelectorAll("[required]").forEach((field) => {
                field.classList.toggle("invalid", !field.value.trim());
                valid = valid && Boolean(field.value.trim());
            });

            const email = form.querySelector("input[type='email']");
            if (email && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email.value)) {
                email.classList.add("invalid");
                valid = false;
            }

            const cgpa = form.querySelector("input[name='cgpa']");
            const attendance = form.querySelector("input[name='attendance_percentage']");
            if (cgpa && (Number(cgpa.value) < 0 || Number(cgpa.value) > 10)) valid = false;
            if (attendance && (Number(attendance.value) < 0 || Number(attendance.value) > 100)) valid = false;

            if (!valid) {
                event.preventDefault();
                alert("Please correct highlighted fields before submitting.");
            }
        });
    });
});
