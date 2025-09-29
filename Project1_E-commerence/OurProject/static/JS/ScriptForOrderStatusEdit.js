document.addEventListener('DOMContentLoaded', function() {
    // Attach click event to all "Edit Status" buttons
    document.querySelectorAll('button[data-order-id]').forEach(button => {
        button.addEventListener('click', function() {
            const orderId = this.getAttribute('data-order-id');
            const form = document.getElementById(`edit-form-${orderId}`);
            if(form) form.classList.toggle('hidden');
        });
    });

    // Attach cancel functionality
    document.querySelectorAll('.cancel-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            this.closest('form').classList.add('hidden');
        });
    });
});