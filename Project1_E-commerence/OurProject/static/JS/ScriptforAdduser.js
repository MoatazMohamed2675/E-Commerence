document.addEventListener("DOMContentLoaded", function () {
    const addBtn = document.getElementById("add-user-btn");
    const formDiv = document.getElementById("add-user-form");
    const cancelBtn = document.getElementById("cancel-btn");

    if (addBtn && formDiv && cancelBtn) {
        // Show form
        addBtn.addEventListener("click", () => {
            formDiv.classList.remove("hidden");
        });

        // Hide form
        cancelBtn.addEventListener("click", () => {
            formDiv.classList.add("hidden");
        });
    }
});
document.addEventListener("DOMContentLoaded", () => {
    const editFormContainer = document.getElementById("edit-user-form");
    const editUserForm = document.getElementById("update-user-form");
    const cancelBtn = document.getElementById("cancel-edit-btn");

    document.querySelectorAll(".edit-user-btn").forEach(button => {
        button.addEventListener("click", () => {
            const userId = button.dataset.id;

            // Fill values
            document.getElementById("edit-first-name").value = button.dataset.firstName;
            document.getElementById("edit-last-name").value = button.dataset.lastName;
            document.getElementById("edit-email").value = button.dataset.email;
            document.getElementById("edit-phone").value = button.dataset.phone;
            document.getElementById("edit-role").value = button.dataset.role;

            editFormContainer.classList.remove("hidden");
        });
    });

    cancelBtn.addEventListener("click", () => {
        editFormContainer.classList.add("hidden");
    });
});

setTimeout(() => {
        const container = document.getElementById("toast-container");
        if (container) {
            container.style.transition = "opacity 0.5s ease";
            container.style.opacity = "0";
            setTimeout(() => container.remove(), 500);
        }
    }, 3000);

    

    