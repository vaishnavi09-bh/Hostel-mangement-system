
// Display current date
const dateElement = document.getElementById("currentDate");

if (dateElement) {
    dateElement.textContent = new Date().toLocaleDateString("en-IN", {
        weekday: "long",
        day: "numeric",
        month: "long",
        year: "numeric"
    });
}

// Mobile sidebar
const menuToggle = document.getElementById("menuToggle");
const sidebar = document.getElementById("sidebar");

menuToggle.addEventListener("click", () => {
    sidebar.classList.toggle("open");
});

// Close mobile sidebar after navigation
document.querySelectorAll(".nav-link").forEach(link => {
    link.addEventListener("click", () => {
        sidebar.classList.remove("open");

        document.querySelectorAll(".nav-link").forEach(item => {
            item.classList.remove("active");
        });

        link.classList.add("active");
    });
});

// Weekly attendance chart
const attendanceCanvas = document.getElementById("attendanceChart");

new Chart(attendanceCanvas, {
    type: "bar",
    data: {
        labels: ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        datasets: [
            {
                label: "Present",
                data: [440, 452, 438, 460, 445, 452, 452],
                backgroundColor: "#b95708",
                borderRadius: 5
            },
            {
                label: "Absent",
                data: [46, 34, 48, 26, 41, 34, 34],
                backgroundColor: "#e9b88e",
                borderRadius: 5
            }
        ]
    },
    options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
            legend: {
                position: "bottom",
                labels: {
                    usePointStyle: true,
                    boxWidth: 8,
                    font: { size: 11 }
                }
            }
        },
        scales: {
            y: {
                beginAtZero: true,
                grid: { color: "#f1ece6" }
            },
            x: {
                grid: { display: false }
            }
        }
    }
});

// Attendance distribution chart
const distributionCanvas = document.getElementById("distributionChart");

new Chart(distributionCanvas, {
    type: "doughnut",
    data: {
        labels: ["Present", "Absent"],
        datasets: [{
            data: [452, 34],
            backgroundColor: ["#217748", "#d85b39"],
            borderWidth: 0,
            hoverOffset: 5
        }]
    },
    options: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: "68%",
        plugins: {
            legend: {
                position: "bottom",
                labels: {
                    usePointStyle: true,
                    boxWidth: 8,
                    font: { size: 11 }
                }
            }
        }
    }
});

// Demo message
function showDemoMessage() {
    const toast = document.getElementById("toast");

    toast.textContent =
        "This feature will work after backend integration.";

    toast.classList.add("show");

    setTimeout(() => {
        toast.classList.remove("show");
    }, 2500);
}
