// js/agent.js

async function getAgent() {

    const id = document.getElementById("agentId").value;
    const container = document.getElementById("agent");

    if (!id) {
        container.innerText = "Please enter agent ID.";
        return;
    }

    try {
        const res = await fetch(BASE_URL + "/agent/" + id);
        const data = await res.json();

        if (data.error) {
            container.innerText = data.error;
            return;
        }

        container.innerHTML = `
            <p><b>Name:</b> ${data.name}</p>
            <p><b>Email:</b> ${data.email}</p>
            <p><b>Phone:</b> ${data.phone}</p>
        `;

    } catch (error) {
        container.innerText = "Error fetching agent.";
    }
}