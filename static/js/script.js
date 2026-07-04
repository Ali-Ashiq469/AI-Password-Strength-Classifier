// ===============================
// DOM Elements
// ===============================

const passwordInput = document.getElementById("password");
const togglePassword = document.getElementById("togglePassword");
const analyzeBtn = document.querySelector(".analyze-btn");

const strengthText = document.getElementById("strengthText");
const scoreText = document.getElementById("score");
const entropyText = document.getElementById("entropy");
const crackTimeText = document.getElementById("crackTime");

const generatedPassword = document.getElementById("generatedPassword");
const copyPassword = document.getElementById("copyPassword");

const strengthFill = document.querySelector(".strength-fill");

const weakCount = document.getElementById("weakCount");
const mediumCount = document.getElementById("mediumCount");
const strongCount = document.getElementById("strongCount");

// ===============================
// Show / Hide Password
// ===============================

togglePassword.addEventListener("click", () => {

    if (passwordInput.type === "password") {

        passwordInput.type = "text";
        togglePassword.innerHTML = "🙈 Hide";

    } else {

        passwordInput.type = "password";
        togglePassword.innerHTML = "👁 Show";

    }

});

// ===============================
// Analyze Password
// ===============================

analyzeBtn.addEventListener("click", async () => {

    const password = passwordInput.value.trim();

    if (password === "") {

        alert("Please enter a password.");

        return;

    }

    try {

        const response = await fetch("/analyze", {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                password: password

            })

        });

        const data = await response.json();

        updateUI(data);

        loadStats();

    }

    catch (error) {

        alert("Unable to connect to Flask Server.");

        console.error(error);

    }

});

// ===============================
// Update UI
// ===============================

function updateUI(data) {

    strengthText.innerHTML = data.strength;

    scoreText.innerHTML = data.score + " / 100";

    entropyText.innerHTML = data.entropy + " Bits";

    crackTimeText.innerHTML = data.crack;

    generatedPassword.innerHTML = data.suggestion;

    strengthFill.style.width = data.score + "%";

    if (data.strength === "Weak") {

        strengthFill.style.background = "#ff1744";

        strengthText.style.color = "#ff1744";

    }

    else if (data.strength === "Medium") {

        strengthFill.style.background = "#ff9800";

        strengthText.style.color = "#ff9800";

    }

    else {

        strengthFill.style.background = "#00e676";

        strengthText.style.color = "#00e676";

    }

}

// ===============================
// Copy Password
// ===============================

copyPassword.addEventListener("click", () => {

    navigator.clipboard.writeText(

        generatedPassword.innerHTML

    );

    copyPassword.innerHTML = "✅ Copied";

    setTimeout(() => {

        copyPassword.innerHTML = "📋 Copy Password";

    }, 2000);

});

// ===============================
// Load Dashboard Statistics
// ===============================

let chart = null;

async function loadStats() {

    try {

        const response = await fetch("/stats");

        const data = await response.json();

        weakCount.innerHTML = data.Weak;

        mediumCount.innerHTML = data.Medium;

        strongCount.innerHTML = data.Strong;

        createChart(data);

    }

    catch (error) {

        console.log(error);

    }

}

// ===============================
// Chart
// ===============================

function createChart(data) {

    const ctx = document.getElementById("chart");

    if(chart){

        chart.destroy();

    }

    chart = new Chart(ctx, {

        type: "doughnut",

        data: {

            labels: [

                "Weak",

                "Medium",

                "Strong"

            ],

            datasets: [{

                data: [

                    data.Weak,

                    data.Medium,

                    data.Strong

                ],

                backgroundColor: [

                    "#ff1744",

                    "#ff9800",

                    "#00e676"

                ]

            }]

        },

        options: {

            responsive: true,

            plugins: {

                legend: {

                    labels: {

                        color: "white"

                    }

                }

            }

        }

    });

}

// ===============================
// Auto Load
// ===============================

loadStats();