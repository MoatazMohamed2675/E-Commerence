    document.addEventListener("DOMContentLoaded", function () {
   const editBtn = document.getElementById('edit-profile-btn');
    const editForm = document.getElementById('edit-profile-form');

    const passwordBtn = document.getElementById('change-password-btn');
    const passwordForm = document.getElementById('change-password-form');

    editBtn.addEventListener('click', () => {
        editForm.classList.toggle('hidden');
        passwordForm.classList.add('hidden'); // hide password form if open
    });

    passwordBtn.addEventListener('click', () => {
        passwordForm.classList.toggle('hidden');
        editForm.classList.add('hidden'); // hide edit form if open
    });

    })