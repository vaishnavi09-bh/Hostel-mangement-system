
document.addEventListener("DOMContentLoaded", () => {
    const tableBody = document.getElementById("leaveTableBody");
    const searchInput = document.getElementById("searchInput");
    const statusFilter = document.getElementById("statusFilter");
    const typeFilter = document.getElementById("typeFilter");
    const resetFilters = document.getElementById("resetFilters");

    const modal = document.getElementById("leaveModal");
    const closeModal = document.getElementById("closeModal");
    const approveBtn = document.getElementById("approveBtn");
    const rejectBtn = document.getElementById("rejectBtn");

    let selectedRow = null;

    // Update dashboard statistics
    function updateCounts() {
        const rows = [...tableBody.querySelectorAll("tr")];

        const counts = {
            total: rows.length,
            Pending: 0,
            Approved: 0,
            Rejected: 0
        };

        rows.forEach(row => {
            counts[row.dataset.status]++;
        });

        document.getElementById("totalCount").textContent = counts.total;
        document.getElementById("pendingCount").textContent = counts.Pending;
        document.getElementById("approvedCount").textContent = counts.Approved;
        document.getElementById("rejectedCount").textContent = counts.Rejected;
    }

    // Search and filter applications
    function filterApplications() {
        const searchValue = searchInput.value.trim().toLowerCase();
        const selectedStatus = statusFilter.value;
        const selectedType = typeFilter.value;

        let visibleRows = 0;

        [...tableBody.querySelectorAll("tr")].forEach(row => {
            const studentText = row.cells[0].textContent.toLowerCase();

            const matchesSearch = studentText.includes(searchValue);
            const matchesStatus =
                selectedStatus === "all" ||
                row.dataset.status === selectedStatus;

            const matchesType =
                selectedType === "all" ||
                row.dataset.type === selectedType;

            const isVisible =
                matchesSearch && matchesStatus && matchesType;

            row.hidden = !isVisible;

            if (isVisible) visibleRows++;
        });

        document.getElementById("emptyState").hidden = visibleRows > 0;
    }

    // Open application details
    function openModal(button) {
        selectedRow = button.closest("tr");

        document.getElementById("detailName").textContent = button.dataset.name;
        document.getElementById("detailRoll").textContent = button.dataset.roll;
        document.getElementById("detailType").textContent = button.dataset.type;
        document.getElementById("detailFrom").textContent = button.dataset.from;
        document.getElementById("detailTo").textContent = button.dataset.to;
        document.getElementById("detailReason").textContent = button.dataset.reason;

        const isPending = selectedRow.dataset.status === "Pending";

        approveBtn.hidden = !isPending;
        rejectBtn.hidden = !isPending;

        modal.classList.add("active");
        modal.setAttribute("aria-hidden", "false");
    }

    // Close modal
    function closeApplicationModal() {
        modal.classList.remove("active");
        modal.setAttribute("aria-hidden", "true");
        selectedRow = null;
    }

    // Approve or reject an application
    function updateStatus(newStatus) {
        if (!selectedRow) return;

        const confirmed = confirm(
            `Are you sure you want to ${newStatus.toLowerCase()} this leave application?`
        );

        if (!confirmed) return;

        selectedRow.dataset.status = newStatus;

        const statusElement = selectedRow.querySelector(".leave-status");
        statusElement.textContent = newStatus;
        statusElement.className = `leave-status ${newStatus.toLowerCase()}`;

        updateCounts();
        filterApplications();
        closeApplicationModal();

        alert(
            `Application ${newStatus.toLowerCase()} in this demo. Connect the backend to save this decision permanently.`
        );
    }

    // Event listeners
    searchInput.addEventListener("input", filterApplications);
    statusFilter.addEventListener("change", filterApplications);
    typeFilter.addEventListener("change", filterApplications);

    resetFilters.addEventListener("click", () => {
        searchInput.value = "";
        statusFilter.value = "all";
        typeFilter.value = "all";
        filterApplications();
    });

    tableBody.addEventListener("click", event => {
        const button = event.target.closest(".view-application-btn");

        if (button) {
            openModal(button);
        }
    });

    closeModal.addEventListener("click", closeApplicationModal);

    modal.addEventListener("click", event => {
        if (event.target === modal) {
            closeApplicationModal();
        }
    });

    document.addEventListener("keydown", event => {
        if (event.key === "Escape" && modal.classList.contains("active")) {
            closeApplicationModal();
        }
    });

    approveBtn.addEventListener("click", () => updateStatus("Approved"));
    rejectBtn.addEventListener("click", () => updateStatus("Rejected"));

    // Initial page setup
    updateCounts();
    filterApplications();
});
