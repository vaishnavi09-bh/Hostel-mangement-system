
document.addEventListener("DOMContentLoaded", async () => {
    const container = document.getElementById("sidebar-container");

    if (!container) return;

    try {
        const response = await fetch("./components/sidebar.html");

        if (!response.ok) {
            throw new Error(`Sidebar loading failed: ${response.status}`);
        }

        container.innerHTML = await response.text();

        const sidebar = document.getElementById("sidebar");
        const overlay = document.getElementById("sidebarOverlay");
        const menuToggle = document.getElementById("menuToggle");

        // Highlight current page
        const currentPage = document.body.dataset.page;

        document.querySelectorAll(".nav-link").forEach(link => {
            if (link.dataset.page === currentPage) {
                link.classList.add("active");
            }
        });

        // Mobile menu
        function closeSidebar() {
            sidebar?.classList.remove("open");
            overlay?.classList.remove("show");
        }

        menuToggle?.addEventListener("click", () => {
            sidebar?.classList.toggle("open");
            overlay?.classList.toggle("show");
        });

        overlay?.addEventListener("click", closeSidebar);

        // Close mobile menu after navigation
        document.querySelectorAll(".nav-link").forEach(link => {
            link.addEventListener("click", () => {
                if (window.innerWidth <= 768) {
                    closeSidebar();
                }
            });
        });

    } catch (error) {
        console.error("Unable to load sidebar:", error);
        container.textContent = "Sidebar could not be loaded.";
    }
});
