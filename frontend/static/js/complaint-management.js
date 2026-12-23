
document.addEventListener("DOMContentLoaded", () => {

    // Shared temporary complaint storage
    const STORAGE_KEY = "hostelComplaints";

    function getComplaints() {
        try {
            const data = JSON.parse(
                localStorage.getItem(STORAGE_KEY) || "[]"
            );

            return Array.isArray(data) ? data : [];
        } catch (error) {
            console.error("Unable to read complaints:", error);
            return [];
        }
    }

    function saveComplaints(complaints) {
        localStorage.setItem(
            STORAGE_KEY,
            JSON.stringify(complaints)
        );
    }

    function getComplaintById(id) {
        return getComplaints().find(item => item.id === id);
    }

    function getStatusClass(status) {
        return status.toLowerCase().replace(/\s+/g, "-");
    }

    function escapeHTML(value) {
        return String(value ?? "").replace(/[&<>"']/g, char => ({
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#39;"
        })[char]);
    }

    // =====================================
    // COMPLAINT MANAGEMENT PAGE
    // =====================================

    const tableBody = document.getElementById("complaintTableBody");

    if (tableBody) {

        const searchInput = document.getElementById("complaintSearch");
        const emptyState = document.getElementById("complaintEmpty");
        const tabs = document.querySelectorAll(".complaint-tab");

        let selectedFilter = "All";

        function renderComplaints() {

            const complaints = getComplaints();
            const search = searchInput.value.trim().toLowerCase();

            const filtered = complaints.filter(complaint => {

                const matchesStatus =
                    selectedFilter === "All" ||
                    complaint.status === selectedFilter;

                const searchText = [
                    complaint.id,
                    complaint.title,
                    complaint.studentName,
                    complaint.category
                ].join(" ").toLowerCase();

                return matchesStatus && searchText.includes(search);
            });

            tableBody.innerHTML = "";

            filtered.forEach(complaint => {

                const statusClass = getStatusClass(complaint.status);

                let action = "";

                if (complaint.status === "Pending") {
                    action = `
                        <a class="table-btn"
                           href="./complaint-details.html?id=${encodeURIComponent(complaint.id)}">
                           Inspect
                        </a>`;
                } else if (complaint.status === "In Progress") {
                    action = `
                        <a class="table-btn"
                           href="./complaint-details.html?id=${encodeURIComponent(complaint.id)}">
                           View
                        </a>
                        <a class="table-btn primary-table-btn"
                           href="./resolve-complaint.html?id=${encodeURIComponent(complaint.id)}">
                           Resolve
                        </a>`;
                } else {
                    action = `
                        <a class="table-btn"
                           href="./complaint-details.html?id=${encodeURIComponent(complaint.id)}">
                           History
                        </a>`;
                }

                const row = document.createElement("tr");

                row.innerHTML = `
                    <td class="complaint-id">
                        ${escapeHTML(complaint.id)}
                    </td>

                    <td>
                        <strong>${escapeHTML(complaint.title)}</strong>
                        <span class="table-subtext">
                            ${escapeHTML(complaint.studentName)}
                            · ${escapeHTML(complaint.submittedOn || "")}
                        </span>
                    </td>

                    <td>${escapeHTML(complaint.category)}</td>

                    <td>
                        <span class="authenticity">
                            Not verified
                        </span>
                    </td>

                    <td>
                        <span class="complaint-status ${statusClass}">
                            ${escapeHTML(complaint.status)}
                        </span>
                    </td>

                    <td>
                        <div class="table-actions">${action}</div>
                    </td>
                `;

                tableBody.appendChild(row);
            });

            document.getElementById("allCount").textContent =
                complaints.length;

            emptyState.hidden = filtered.length !== 0;

            if (complaints.length === 0) {
                emptyState.textContent =
                    "No complaints submitted by students yet.";
            } else if (filtered.length === 0) {
                emptyState.textContent =
                    "No complaints match your search or selected filter.";
            }
        }

        tabs.forEach(tab => {

            tab.addEventListener("click", () => {

                tabs.forEach(item => item.classList.remove("active"));

                tab.classList.add("active");
                selectedFilter = tab.dataset.filter;

                renderComplaints();
            });

        });

        searchInput.addEventListener("input", renderComplaints);

        // Refresh when another page in this browser updates storage
        window.addEventListener("storage", renderComplaints);

        renderComplaints();
    }

    // =====================================
    // COMPLAINT DETAILS PAGE
    // =====================================

    const detailTitle = document.getElementById("detailTitle");

    if (detailTitle) {

        const id = new URLSearchParams(location.search).get("id");
        const complaint = id ? getComplaintById(id) : null;

        if (!complaint) {
            detailTitle.textContent = "Complaint not found";
            document.getElementById("detailDescription").textContent =
                "This complaint does not exist in the current browser storage.";

            document.getElementById("detailCategory").textContent = "-";
            document.getElementById("detailStudent").textContent = "-";
            document.getElementById("detailStudentInfo").textContent = "-";

            document.getElementById("markProgressBtn").hidden = true;
            document.getElementById("proceedResolveBtn").hidden = true;

        } else {

            document.getElementById("detailPageTitle").textContent =
                `Complaint ${complaint.id}`;

            document.getElementById("detailStatus").textContent =
                complaint.status;

            document.getElementById("detailStatus").className =
                `complaint-status ${getStatusClass(complaint.status)}`;

            detailTitle.textContent = complaint.title;

            document.getElementById("detailCategory").textContent =
                complaint.category;

            document.getElementById("detailDescription").textContent =
                complaint.description;

            document.getElementById("detailStudent").textContent =
                complaint.studentName;

            document.getElementById("detailStudentInfo").textContent =
                complaint.studentInfo || "";

            const progressButton =
                document.getElementById("markProgressBtn");

            const resolveButton =
                document.getElementById("proceedResolveBtn");

            resolveButton.href =
                `./resolve-complaint.html?id=${encodeURIComponent(complaint.id)}`;

            if (complaint.status !== "Pending") {
                progressButton.disabled = true;
                progressButton.textContent =
                    complaint.status === "Resolved"
                        ? "Complaint Resolved"
                        : "Already In Progress";
            }

            if (complaint.status === "Resolved") {
                resolveButton.hidden = true;
            }

            progressButton.addEventListener("click", () => {

                const complaints = getComplaints();

                const index = complaints.findIndex(
                    item => item.id === complaint.id
                );

                if (index === -1) return;

                complaints[index].status = "In Progress";
                saveComplaints(complaints);

                location.reload();
            });
        }
    }

    // =====================================
    // RESOLVE COMPLAINT PAGE
    // =====================================

    const resolveForm = document.getElementById("resolveForm");

    if (resolveForm) {

        const id = new URLSearchParams(location.search).get("id");
        const complaint = id ? getComplaintById(id) : null;

        const feedback = document.getElementById("resolveFeedback");

        if (!complaint) {

            resolveForm.querySelectorAll("input, textarea, button")
                .forEach(element => element.disabled = true);

            feedback.textContent = "Complaint not found.";

        } else {

            document.getElementById("resolvePageTitle").textContent =
                `Resolve Complaint ${complaint.id}`;

            if (complaint.status === "Resolved") {
                resolveForm.querySelectorAll("input, textarea, button")
                    .forEach(element => element.disabled = true);

                feedback.textContent = "This complaint is already resolved.";
            }

            const fileInput =
                document.getElementById("resolutionPhoto");

            const preview =
                document.getElementById("resolutionPreview");

            let previewURL = null;

            fileInput.addEventListener("change", () => {

                const file = fileInput.files[0];

                if (!file) return;

                if (!file.type.startsWith("image/")) {
                    alert("Please select a valid image.");
                    fileInput.value = "";
                    return;
                }

                if (previewURL) URL.revokeObjectURL(previewURL);

                previewURL = URL.createObjectURL(file);

                preview.innerHTML = "";

                const image = document.createElement("img");
                image.src = previewURL;
                image.alt = "Resolution evidence preview";

                preview.appendChild(image);
            });

            resolveForm.addEventListener("submit", event => {

                event.preventDefault();

                if (!resolveForm.reportValidity()) return;

                const summary = document
                    .getElementById("resolutionSummary")
                    .value.trim();

                const complaints = getComplaints();

                const index = complaints.findIndex(
                    item => item.id === complaint.id
                );

                if (index === -1) {
                    feedback.textContent = "Complaint not found.";
                    return;
                }

                complaints[index].status = "Resolved";
                complaints[index].resolution = summary;

                saveComplaints(complaints);

                alert(
                    "Complaint marked as resolved in this browser demo."
                );

                location.href =
                    `./complaint-details.html?id=${encodeURIComponent(complaint.id)}`;
            });
        }
    }

});

