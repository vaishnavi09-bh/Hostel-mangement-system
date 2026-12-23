document.addEventListener("DOMContentLoaded", () => {

    // 1. Role Selection
    const roleButtons = document.querySelectorAll(".role-btn");
    const roleHint = document.getElementById("roleHint");

    const roleMessages = {
        warden: `
            <strong>Warden:</strong>
            Access biometric attendance, student records,
            leave approvals, complaint management and notices.
        `,

        student: `
            <strong>Student:</strong>
            Access your profile, hostel information,
            notices and student services.
        `,

        principal: `
            <strong>Principal:</strong>
            Access hostel overview, management reports,
            student records and administrative information.
        `
    };

    roleButtons.forEach((button) => {
        button.addEventListener("click", () => {

            roleButtons.forEach((btn) => {
                btn.classList.remove("active");
                btn.setAttribute("aria-pressed", "false");
            });

            button.classList.add("active");
            button.setAttribute("aria-pressed", "true");

            const selectedRole = button.dataset.role;

            if (roleHint && roleMessages[selectedRole]) {
                roleHint.innerHTML = roleMessages[selectedRole];
            }
        });
    });


    // 2. Password Show / Hide
    const passwordInput = document.getElementById("password");
    const togglePassword = document.getElementById("togglePassword");

    if (passwordInput && togglePassword) {

        togglePassword.addEventListener("click", () => {

            const isHidden = passwordInput.type === "password";

            passwordInput.type = isHidden ? "text" : "password";

            togglePassword.textContent = isHidden ? "Hide" : "◉";

            togglePassword.setAttribute(
                "aria-label",
                isHidden ? "Hide password" : "Show password"
            );
        });
    }


    // 3. Login Form Validation (Frontend Preview Only)
    const loginForm = document.getElementById("loginForm");
    const emailInput = document.getElementById("email");
    const formMessage = document.getElementById("formMessage");

    if (loginForm) {

        loginForm.addEventListener("submit", (event) => {

            event.preventDefault();

            const email = emailInput?.value.trim();
            const password = passwordInput?.value;

            if (formMessage) {
                formMessage.textContent = "";
            }

            if (!email || !password) {

                if (formMessage) {
                    formMessage.textContent =
                        "Please enter your email/ID and password.";

                    formMessage.style.color = "#dc2626";
                }

                return;
            }

            if (formMessage) {
                formMessage.textContent =
                    "Frontend preview: Django authentication is not connected.";

                formMessage.style.color = "#b45309";
            }
        });
    }

});