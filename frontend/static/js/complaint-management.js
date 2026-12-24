
document.addEventListener("DOMContentLoaded", function () {

    // Initialize Bootstrap tooltips safely
    if (window.bootstrap?.Tooltip) {
        document.querySelectorAll('[data-bs-toggle="tooltip"]')
            .forEach(element => {
                new bootstrap.Tooltip(element);
            });
    }

    // Make complaint rows clickable
    const table = document.querySelector("#complaintsTable");

    if (table) {
        table.querySelectorAll("tbody tr").forEach(row => {

            const detailLink = row.querySelector(
                'a[href]:not([href="#"])'
            );

            if (!detailLink) return;

            row.style.cursor = "pointer";

            row.addEventListener("click", function (event) {

                // Ignore clicks on interactive elements
                if (
                    event.target.closest(
                        "a, button, input, select, textarea, label"
                    )
                ) {
                    return;
                }

                window.location.href = detailLink.href;
            });
        });
    }

    // Auto-submit only complaint filter forms
    document.querySelectorAll(".complaint-filter").forEach(form => {

        form.querySelectorAll("select").forEach(select => {
            select.addEventListener("change", function () {
                form.requestSubmit();
            });
        });

    });

});
