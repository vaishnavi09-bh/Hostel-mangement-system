
document.addEventListener("DOMContentLoaded", () => {
    const editBtn = document.getElementById("editProfileBtn");
    const cancelBtn = document.getElementById("cancelEdit");
    const saveBtn = document.getElementById("saveProfile");
    const profileForm = document.getElementById("profileForm");
    const editActions = document.querySelector(".edit-actions");

    if (!editBtn || !profileForm || !editActions) return;

    const editableFields = profileForm.querySelectorAll("[data-editable]");
    let originalValues = [];

    editBtn.addEventListener("click", () => {
        originalValues = Array.from(editableFields).map(
            field => field.value
        );

        editableFields.forEach(field => {
            field.disabled = false;
        });

        editBtn.hidden = true;
        editActions.hidden = false;
    });

    cancelBtn.addEventListener("click", () => {
        editableFields.forEach((field, index) => {
            field.value = originalValues[index];
            field.disabled = true;
        });

        editBtn.hidden = false;
        editActions.hidden = true;
    });

    profileForm.addEventListener("submit", event => {
        event.preventDefault();

        alert("Frontend preview updated. Database saving requires backend integration.");

        editableFields.forEach(field => {
            field.disabled = true;
        });

        editBtn.hidden = false;
        editActions.hidden = true;
    });
});
