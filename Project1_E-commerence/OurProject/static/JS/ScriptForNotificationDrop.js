document.addEventListener("DOMContentLoaded", () => {
    const bellButton = document.getElementById("notification-bell");
    const dropdown = document.getElementById("notification-dropdown");
    const badge = document.getElementById("notification-badge");

    // Toggle dropdown when clicking bell
    bellButton.addEventListener("click", (event) => {
        event.stopPropagation(); // prevent body click from closing immediately
        dropdown.classList.toggle("hidden");
    });

    // Close dropdown if clicked outside
    document.addEventListener("click", (event) => {
        if (!bellButton.contains(event.target) && !dropdown.contains(event.target)) {
            dropdown.classList.add("hidden");
        }
    });

    // Example: Update badge count dynamically (server-rendered count on load)
    const unreadCount = parseInt(badge.dataset.count || "0");
    if (unreadCount > 0) {
        badge.textContent = unreadCount;
        badge.classList.remove("hidden");
    } else {
        badge.classList.add("hidden");
    }
});
