// js/prediction.js

async function predict() {

    const income = Number(document.getElementById("income").value);
    const co_income = Number(document.getElementById("co_income").value);
    const loan = Number(document.getElementById("loan").value);
    const credit = document.getElementById("credit").value;

    const resultEl = document.getElementById("result");

    // ==============================
    // ✅ VALIDATION
    // ==============================
    if (!income || !loan || credit === "") {
        resultEl.innerHTML = "⚠️ Please fill all required fields correctly.";
        return;
    }

    // Convert to numbers
    const creditValue = Number(credit);

    resultEl.innerHTML = "⏳ Predicting...";

    // ==============================
    // 📊 FEATURE ARRAY (MATCH BACKEND)
    // ==============================
    const features = [
        1,              // Gender (Male)
        1,              // Married (Yes)
        0,              // Dependents (0)
        0,              // Education (Graduate)
        0,              // Self Employed (No)
        income,
        co_income,
        loan,
        360,            // Loan Term
        creditValue,
        2               // Property Area (Urban)
    ];

    try {
        const data = await apiRequest("/predict/", "POST", { features });

        // ==============================
        // 🎯 RESULT UI
        // ==============================
        if (data.code === 1) {
            resultEl.innerHTML = `
                <div style="
                    background: rgba(0,255,150,0.15);
                    padding: 15px;
                    border-radius: 12px;
                    color: #00ff9d;
                    font-weight: bold;
                    text-align:center;
                ">
                    ✅ Loan Approved
                </div>
            `;
        }
        else if (data.code === 0) {
            resultEl.innerHTML = `
                <div style="
                    background: rgba(255,0,0,0.15);
                    padding: 15px;
                    border-radius: 12px;
                    color: #ff4d4d;
                    font-weight: bold;
                    text-align:center;
                ">
                    ❌ Loan Rejected
                </div>
            `;
        }
        else {
            resultEl.innerHTML = `
                <div style="color: orange;">
                    ⚠️ Unexpected response from server
                </div>
            `;
        }

    } catch (error) {
        console.error("Prediction Error:", error);

        resultEl.innerHTML = `
            <div style="color:red;">
                ❌ Prediction failed. Check backend.
            </div>
        `;
    }
}