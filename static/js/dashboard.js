/*
File Description: Dashboard statistic count-up animation for metric cards.
Project Name: Student Management System
*/
document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll("[data-stat]").forEach((item) => {
        const rawValue = Number(item.dataset.stat);
        if (Number.isNaN(rawValue)) return;
        const suffix = item.textContent.includes("%") ? "%" : "";
        let current = 0;
        const steps = 24;
        const increment = rawValue / steps;
        const timer = setInterval(() => {
            current += increment;
            if (current >= rawValue) {
                current = rawValue;
                clearInterval(timer);
            }
            item.textContent = `${Number.isInteger(rawValue) ? Math.round(current) : current.toFixed(2)}${suffix}`;
        }, 20);
    });
});
