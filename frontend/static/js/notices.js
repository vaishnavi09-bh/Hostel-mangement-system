
document.addEventListener("DOMContentLoaded", () => {

    const noticeForm = document.getElementById("noticeForm");
    const titleInput = document.getElementById("noticeTitle");
    const descriptionInput = document.getElementById("noticeDescription");
    const dateInput = document.getElementById("publishingDate");
    const fileInput = document.getElementById("noticeAttachment");
    const attachmentText = document.getElementById("attachmentText");
    const characterCount = document.getElementById("characterCount");
    const noticeMessage = document.getElementById("noticeMessage");

    if (!noticeForm) return;

    // Set today's date as the default publishing date.
    const today = new Date();
    const localDate = [
        today.getFullYear(),
        String(today.getMonth() + 1).padStart(2, "0"),
        String(today.getDate()).padStart(2, "0")
    ].join("-");

    dateInput.min = localDate;
    dateInput.value = localDate;

    // Character counter.
    descriptionInput.addEventListener("input", () => {
        characterCount.textContent = descriptionInput.value.length;
    });

    // Attachment validation.
    fileInput.addEventListener("change", () => {

        const file = fileInput.files[0];

        if (!file) {
            attachmentText.textContent =
                "Attach official circular document";
            return;
        }

        const allowedTypes = [
            "application/pdf",
            "image/jpeg",
            "image/png",
            "image/webp"
        ];

        const maxSize = 5 * 1024 * 1024;

        if (!allowedTypes.includes(file.type)) {
            showMessage("Please select a PDF or supported image file.", "error");
            fileInput.value = "";
            attachmentText.textContent =
                "Attach official circular document";
            return;
        }

        if (file.size > maxSize) {
            showMessage("File size must not exceed 5 MB.", "error");
            fileInput.value = "";
            attachmentText.textContent =
                "Attach official circular document";
            return;
        }

        clearMessage();
        attachmentText.textContent = file.name;
    });

    // Form submission - frontend preview only.
    noticeForm.addEventListener("submit", (event) => {

        event.preventDefault();

        const title = titleInput.value.trim();
        const description = descriptionInput.value.trim();
        const publishingDate = dateInput.value;

        if (!title || !description || !publishingDate) {
            showMessage("Please fill in all required fields.", "error");
            return;
        }

        showMessage(
            "Notice form validated successfully. Backend publishing is not connected yet.",
            "success"
        );

    });

    // Reset form.
    noticeForm.addEventListener("reset", () => {

        setTimeout(() => {
            characterCount.textContent = "0";
            attachmentText.textContent =
                "Attach official circular document";

            clearMessage();

            dateInput.value = localDate;
        }, 0);

    });

    function showMessage(message, type) {
        noticeMessage.textContent = message;
        noticeMessage.className = `notice-message ${type}`;
    }

    function clearMessage() {
        noticeMessage.textContent = "";
        noticeMessage.className = "notice-message";
    }

});
