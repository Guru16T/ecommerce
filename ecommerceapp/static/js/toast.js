document.addEventListener("DOMContentLoaded", () => {
    const toasts = document.querySelectorAll(".msg-toast");

    toasts.forEach(toast => {
        setTimeout(() => {
            toast.remove();
        }, 3000);
    });
});