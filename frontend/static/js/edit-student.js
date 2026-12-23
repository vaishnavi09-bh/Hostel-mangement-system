
document.addEventListener("DOMContentLoaded", () => {

    const form = document.getElementById("editStudentForm");
    const rollNumber = document.getElementById("rollNumber");
    const username = document.getElementById("username");
    const deactivateBtn = document.getElementById("deactivateBtn");

    // Generate username from manually entered college roll number
    function generateUsername() {
    const roll = rollNumber.value.trim().toLowerCase();

    if (!roll) {
        username.value = "";
        return;
    }

    const randomCode = Math.random()
        .toString(36)
        .substring(2, 6);

    username.value = `student_${roll}_${randomCode}`;
}
    // Update username whenever roll number changes
    rollNumber.addEventListener("input", generateUsername);

    // Generate initial username
    generateUsername();

    // Save student form
    form.addEventListener("submit", (event) => {
        event.preventDefault();

        if (!form.reportValidity()) return;

        const studentData = Object.fromEntries(
            new FormData(form).entries()
        );

        console.log("Student details:", studentData);

        alert(
            "Student details validated successfully. Backend integration is required to save the data."
        );
    });

    // Deactivate student
    deactivateBtn.addEventListener("click", () => {

        const confirmed = confirm(
            "Are you sure you want to deactivate this student?"
        );

        if (confirmed) {
            alert(
                "Deactivation requires backend integration."
            );
        }

    });

});
