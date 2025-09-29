
document.addEventListener("DOMContentLoaded", function () {
    const categoryFilter = document.querySelectorAll("select")[0]; // category filter
    const sortFilter = document.querySelectorAll("select")[1]; // sort filter
    const tbody = document.querySelector("#products-table tbody");

    function filterAndSort() {
        let rows = Array.from(tbody.querySelectorAll("tr"));

        const category = categoryFilter.value;
        const sort = sortFilter.value;

        // --- FILTER BY CATEGORY ---
        rows.forEach(row => {
            let cellCategory = row.cells[2]?.textContent.trim(); // 3rd column = Category
            if (category === "All Categories" || cellCategory === category) {
                row.style.display = "";
            } else {
                row.style.display = "none";
            }
        });

        // --- SORT ---
        let visibleRows = rows.filter(r => r.style.display !== "none");

        visibleRows.sort((a, b) => {
            let priceA = parseFloat(a.cells[5]?.textContent.trim()) || 0; // Price column
            let priceB = parseFloat(b.cells[5]?.textContent.trim()) || 0;


            if (sort === "Sort by: Price (High to Low)") {
                return priceB - priceA;
            }
            if (sort === "Sort by: Price (Low to High)") {
                return priceA - priceB;
            }
            return 0;
        });

        // Re-append sorted rows
        visibleRows.forEach(row => tbody.appendChild(row));
    }

    categoryFilter.addEventListener("change", filterAndSort);
    sortFilter.addEventListener("change", filterAndSort);

    filterAndSort(); // run once on page load
});

document.addEventListener("DOMContentLoaded", () => {
    const categoryFilter = document.getElementById("categoryFilter");
    const sortFilter = document.getElementById("sortFilter");
    const categoryBlocks = document.querySelectorAll(".mb-10");

    function filterAndSort() {
        const selectedCategory = categoryFilter.value;
        const sortOrder = sortFilter.value;

        categoryBlocks.forEach(block => {
            const categoryName = block.querySelector("h2").innerText.trim();
            const grid = block.querySelector(".grid");
            const cards = Array.from(grid.querySelectorAll(".card-hover"));

            // Filter logic
            let visibleCount = 0;
            cards.forEach(card => {
                if (selectedCategory === "all" || categoryName === selectedCategory) {
                    card.style.display = "";
                    visibleCount++;
                } else {
                    card.style.display = "none";
                }
            });

            // Hide whole category block if no cards visible
            block.style.display = visibleCount > 0 ? "" : "none";

            // Sort visible cards
            const visibleCards = cards.filter(c => c.style.display !== "none");
            visibleCards.sort((a, b) => {
                const priceA = parseFloat(a.querySelector(".text-primary").innerText.replace(/[^0-9.]/g, "")) || 0;
                const priceB = parseFloat(b.querySelector(".text-primary").innerText.replace(/[^0-9.]/g, "")) || 0;
                return sortOrder === "asc" ? priceA - priceB : priceB - priceA;
            });

            visibleCards.forEach(card => grid.appendChild(card));
        });
    }

    categoryFilter.addEventListener("change", filterAndSort);
    sortFilter.addEventListener("change", filterAndSort);

    // Run once on load
    filterAndSort();
});document.addEventListener("DOMContentLoaded", () => {
    const categoryFilter = document.getElementById("categoryFilter");
    const sortFilter = document.getElementById("sortFilter");
    const categoryBlocks = document.querySelectorAll(".mb-10");

    function filterAndSort() {
        const selectedCategory = categoryFilter.value;
        const sortOrder = sortFilter.value;

        categoryBlocks.forEach(block => {
            const categoryName = block.querySelector("h2").innerText.trim();
            const grid = block.querySelector(".grid");
            const cards = Array.from(grid.querySelectorAll(".card-hover"));

            // Filter logic
            let visibleCount = 0;
            cards.forEach(card => {
                if (selectedCategory === "all" || categoryName === selectedCategory) {
                    card.style.display = "";
                    visibleCount++;
                } else {
                    card.style.display = "none";
                }
            });

            // Hide whole category block if no cards visible
            block.style.display = visibleCount > 0 ? "" : "none";

            // Sort visible cards
            const visibleCards = cards.filter(c => c.style.display !== "none");
            visibleCards.sort((a, b) => {
                const priceA = parseFloat(a.querySelector(".text-primary").innerText.replace(/[^0-9.]/g, "")) || 0;
                const priceB = parseFloat(b.querySelector(".text-primary").innerText.replace(/[^0-9.]/g, "")) || 0;
                return sortOrder === "asc" ? priceA - priceB : priceB - priceA;
            });

            visibleCards.forEach(card => grid.appendChild(card));
        });
    }

    categoryFilter.addEventListener("change", filterAndSort);
    sortFilter.addEventListener("change", filterAndSort);

    // Run once on load
    filterAndSort();
});