document.addEventListener("DOMContentLoaded", function () {
    const addBtn = document.getElementById("add-product-btn");
    const formDiv = document.getElementById("add-product-form");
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
    const editFormContainer = document.getElementById("edit-product-form");
    const editForm = document.getElementById("update-product-form");
    const cancelBtn = document.getElementById("cancel-edit-btn");

    document.querySelectorAll(".edit-product-btn").forEach(button => {
        button.addEventListener("click", () => {
            const productId = button.dataset.id;

            // Set form action dynamically
            editForm.action = `/MyAdmin/update-product/${productId}/`;

            // Fill form fields
            document.getElementById("edit-name").value = button.dataset.name;
            document.getElementById("edit-type").value = button.dataset.type;
            document.getElementById("edit-description").value = button.dataset.description;
            document.getElementById("edit-category").value = button.dataset.category;
            document.getElementById("edit-size").value = button.dataset.size;
            document.getElementById("edit-color").value = button.dataset.color;
            document.getElementById("edit-price").value = button.dataset.price;
            document.getElementById("edit-stock").value = button.dataset.stock;
            document.getElementById("edit-status").value = button.dataset.status;

            // Show form
            editFormContainer.classList.remove("hidden");
        });
    });

    cancelBtn.addEventListener("click", () => {
        editFormContainer.classList.add("hidden");
    });
});