let transactions = [];

document.addEventListener("DOMContentLoaded", async () => {
    await loadTransactions();
});

async function loadTransactions() {

    const response = await fetch("/api/transactions");
    transactions = await response.json();

    populateTransactionSelect();
    renderTransactionTable();
    updateDashboardCounters();

}

function populateTransactionSelect() {

    const select = document.getElementById("transactionSelect");

    select.innerHTML = "";

    transactions.forEach(transaction => {

        const option = document.createElement("option");

        option.value = transaction.transaction_id;

        option.textContent =
            `${transaction.transaction_id} | ${transaction.customer_id} | ${transaction.amount} ${transaction.currency}`;

        select.appendChild(option);

    });

}

function renderTransactionTable() {

    const container = document.getElementById("transactionTable");

    let html = `
        <table class="table table-sm table-hover">
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Cliente</th>
                    <th>Monto</th>
                </tr>
            </thead>
            <tbody>
    `;

    transactions.forEach(transaction => {

        html += `
            <tr>
                <td>${transaction.transaction_id}</td>
                <td>${transaction.customer_id}</td>
                <td>${transaction.amount}</td>
            </tr>
        `;

    });

    html += `
            </tbody>
        </table>
    `;

    container.innerHTML = html;

}

function updateDashboardCounters() {

    document.getElementById("totalTransactions").textContent =
        transactions.length;

    document.getElementById("approvedCount").textContent = "-";

    document.getElementById("blockedCount").textContent = "-";

    document.getElementById("hitlCount").textContent = "-";

}

async function evaluateSelected() {

    const transactionId = document.getElementById("transactionSelect").value;

    const response = await fetch(`/api/evaluate/${transactionId}`);
    const result = await response.json();

    renderResult(result);
    renderAgentRoute(result.agent_route);

}

function renderResult(result) {

    const container = document.getElementById("resultPanel");

    let signalsHtml = "";

    if (result.signals.length === 0) {
        signalsHtml = `<p class="text-success">No se detectaron señales de riesgo.</p>`;
    } else {
        result.signals.forEach(signal => {
            signalsHtml += `<div class="signal-item">${signal}</div>`;
        });
    }

    let policiesHtml = "";

    if (result.internal_policy_citations.length === 0) {
        policiesHtml = `<p class="text-muted">No se activaron políticas internas.</p>`;
    } else {
        result.internal_policy_citations.forEach(policy => {
            policiesHtml += `
                <div class="policy-item">
                    <strong>${policy.policy_id}</strong><br>
                    ${policy.rule}<br>
                    <small>Versión: ${policy.version}</small>
                </div>
            `;
        });
    }

    let externalHtml = "";

    if (result.external_threat_citation === null) {
        externalHtml = `<p class="text-muted">No se encontró evidencia externa relevante.</p>`;
    } else {
        externalHtml = `
            <div class="alert alert-warning">
                <strong>Riesgo externo: ${result.external_threat_citation.risk_level}</strong><br>
                ${result.external_threat_citation.summary}
            </div>
        `;
    }

    const confidencePercent = Math.round(result.confidence * 100);

    const html = `
        <div class="mb-3">
            <h6>Decisión</h6>
            ${getDecisionBadge(result.decision)}
        </div>

        <div class="mb-3">
            <h6>Confianza</h6>
            <div class="progress confidence-bar">
                <div
                    class="progress-bar"
                    role="progressbar"
                    style="width: ${confidencePercent}%;">
                    ${confidencePercent}%
                </div>
            </div>
        </div>

        <div class="mb-3">
            <h6>Explicación para cliente</h6>
            <div class="alert alert-info">
                ${result.explanation_customer}
            </div>
        </div>

        <div class="mb-3">
            <h6>Señales detectadas</h6>
            ${signalsHtml}
        </div>

        <div class="mb-3">
            <h6>Políticas internas aplicadas</h6>
            ${policiesHtml}
        </div>

        <div class="mb-3">
            <h6>Evidencia externa</h6>
            ${externalHtml}
        </div>
    `;

    container.innerHTML = html;

}

function renderAgentRoute(route) {

    const container = document.getElementById("agentRoutePanel");

    let html = "";

    route.forEach((agent, index) => {
        html += `
            <div class="agent-step">
                <strong>${index + 1}.</strong> ${agent}
            </div>
        `;
    });

    container.innerHTML = html;

}

function getDecisionBadge(decision) {

    let color = "secondary";

    if (decision === "APPROVE") {
        color = "success";
    }

    if (decision === "CHALLENGE") {
        color = "warning";
    }

    if (decision === "BLOCK") {
        color = "danger";
    }

    if (decision === "ESCALATE_TO_HUMAN") {
        color = "primary";
    }

    return `<span class="badge bg-${color} badge-decision">${decision}</span>`;

}