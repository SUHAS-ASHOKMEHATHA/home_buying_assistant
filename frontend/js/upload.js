// ==============================
// 📄 UPLOAD + PROCESS FLOW
// ==============================
async function uploadFile() {

    const fileInput = document.getElementById("file");
    const file = fileInput.files[0];
    const output = document.getElementById("output");

    if (!file) {
        output.innerText = "⚠️ Please select a file.";
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    output.innerText = "Uploading and analyzing... ⏳";

    try {
        // ==============================
        // 📤 STEP 1: UPLOAD PDF
        // ==============================
        const uploadRes = await fetch(BASE_URL + "/upload/", {
            method: "POST",
            body: formData
        });

        const uploadData = await uploadRes.json();

        console.log("UPLOAD RESPONSE:", uploadData);

        if (!uploadData.success) {
            output.innerText = "❌ Upload failed.";
            return;
        }

        // ==============================
        // 🧠 STEP 2: EXTRACT DATA
        // ==============================
        const extracted = uploadData.data || {};

        const loanAmount = extracted.loan_amount || 3000000; // fallback
        const interestRate = extracted.interest_rate || "N/A";

        // You can also take credit score from user later
        const creditScore = 720;

        // ==============================
        // 💰 STEP 3: CALL QUOTES API
        // ==============================
        const quoteRes = await fetch(BASE_URL + "/quotes/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                credit_score: creditScore,
                loan_amount: loanAmount
            })
        });

        const quoteData = await quoteRes.json();

        console.log("QUOTES RESPONSE:", quoteData);

        if (!quoteData.success) {
            output.innerText = "❌ Failed to fetch loan quotes.";
            return;
        }

        // ==============================
        // 📊 STEP 4: DISPLAY RESULT
        // ==============================
        const quotes = quoteData.data || [];

        let resultText = "✅ Loan Analysis Result\n\n";

        resultText += `📄 Extracted Data:\n`;
        resultText += `Loan Amount: ₹${loanAmount}\n`;
        resultText += `Interest Rate: ${interestRate}\n\n`;

        resultText += `💰 Recommended Quotes:\n`;

        if (quotes.length === 0) {
            resultText += "No quotes available.";
        } else {
            quotes.forEach((q, i) => {
                resultText += `\nOption ${i + 1}:\n`;
                resultText += `Rate: ${q.rate}%\n`;
                resultText += `Term: ${q.term_years} years\n`;
                resultText += `Monthly EMI: ₹${q.monthly_payment}\n`;
            });
        }

        output.innerText = resultText;

    } catch (error) {
        console.error("UPLOAD ERROR:", error);
        output.innerText = "⚠️ Server error. Please try again.";
    }
}