
const forgotForm = document.getElementById("forgotForm");
const emailInput = document.getElementById("email");
const formMessage = document.getElementById("formMessage");

forgotForm.addEventListener("submit", function (event) {
    event.preventDefault();

    const emailOrId = emailInput.value.trim();

    if (!emailOrId) {
        formMessage.textContent = "Please enter your registered email or ID.";
        formMessage.style.color = "#c0392b";
        return;
    }

    formMessage.textContent =
        "Password reset functionality will be available once the backend is connected.";

    formMessage.style.color = "#a9500b";
});
