// js/quotes.js

async function getQuotes() {

    const credit = document.getElementById("credit").value;
    const loan = document.getElementById("loan").value;
    const container = document.getElementById("quotes");

    container.innerHTML = "Loading...";

    try {
        const data = await apiRequest("/quotes/", "POST", {
            credit_score: credit,
            loan_amount: loan
        });

        container.innerHTML = "";

        if (!data.quotes || data.quotes.length === 0) {
            container.innerHTML = "No quotes available.";
            return;
        }

        data.quotes.forEach(q => {
            container.innerHTML += `
                <div class="card">
                    <h3>Loan Offer</h3>
                    <p>💵 Amount: ${q.loan_amount}</p>
                    <p>📈 Rate: ${q.interest_rate}%</p>
                    <p>📅 Term: ${q.term_years} years</p>
                    <p>💳 EMI: ${q.monthly_payment}</p>
                </div>
            `;
        });

    } catch (error) {
        container.innerHTML = "Error fetching quotes.";
    }
}