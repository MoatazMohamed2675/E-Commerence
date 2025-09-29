document.addEventListener("DOMContentLoaded", () => {
    const notifyFormContainer = document.getElementById("send-notification-form");
    const notifyUserIdField = document.getElementById("notify-user-id");
    const cancelNotifyBtn = document.getElementById("cancel-notification-btn");

    document.querySelectorAll(".notify-user-btn").forEach(button => {
        button.addEventListener("click", () => {
            const userId = button.dataset.id;
            const userName = button.dataset.name;

            notifyUserIdField.value = userId;

            notifyFormContainer.querySelector("h3").textContent = `Send Notification to ${userName}`;

            notifyFormContainer.classList.remove("hidden");
        });
    });

    cancelNotifyBtn.addEventListener("click", () => {
        notifyFormContainer.classList.add("hidden");
    });
});