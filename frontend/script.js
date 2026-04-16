const summaryCards = document.getElementById('summaryCards');
const metricsBox = document.getElementById('metricsBox');
const recommendationRows = document.getElementById('recommendationRows');
const topItemsBox = document.getElementById('topItemsBox');
const statusText = document.getElementById('statusText');
const runPipelineBtn = document.getElementById('runPipelineBtn');

function formatNumber(value) {
  return new Intl.NumberFormat().format(Number(value || 0).toFixed ? Number(value).toFixed(2) : value);
}

async function fetchJSON(url, options = {}) {
  const response = await fetch(url, options);
  if (!response.ok) throw new Error(`Request failed: ${response.status}`);
  return response.json();
}

function renderSummary(cards) {
  const items = [
    ['Total Forecast Sales', cards.total_forecast_sales],
    ['Average Forecast Sales', cards.avg_forecast_sales],
    ['Reorder Needed', cards.reorder_needed_count],
    ['Healthy Stock', cards.healthy_stock_count],
  ];
  summaryCards.innerHTML = items.map(([label, value]) => `
    <div class="card">
      <div class="card-label">${label}</div>
      <div class="card-value">${formatNumber(value)}</div>
    </div>
  `).join('');
}

function renderMetrics(metrics) {
  const entries = Object.entries(metrics || {});
  metricsBox.innerHTML = entries.length
    ? entries.map(([k, v]) => `<div class="metric-item"><span>${k}</span><strong>${v}</strong></div>`).join('')
    : '<p class="muted">No metrics found yet. Run the pipeline first.</p>';
}

function renderRecommendations(rows) {
  recommendationRows.innerHTML = rows.map((row) => {
    const isReorder = row.stock_status === 'Reorder Needed';
    return `
      <tr>
        <td>${row.store}</td>
        <td>${row.item}</td>
        <td>${Number(row.forecast_daily_avg).toFixed(2)}</td>
        <td>${Number(row.next_90d_demand).toFixed(2)}</td>
        <td>${row.safety_stock}</td>
        <td>${row.reorder_point}</td>
        <td>${row.current_stock}</td>
        <td>${row.reorder_qty}</td>
        <td><span class="status-pill ${isReorder ? 'status-reorder' : 'status-healthy'}">${row.stock_status}</span></td>
      </tr>
    `;
  }).join('');
}

function renderTopItems(items) {
  topItemsBox.innerHTML = items.map((item, index) => `
    <div class="top-item">
      <span>#${index + 1} Item ${item.item}</span>
      <strong>${Number(item.next_90d_demand).toFixed(2)}</strong>
    </div>
  `).join('');
}

async function loadDashboard() {
  try {
    const health = await fetchJSON('/api/health');
    statusText.textContent = health.message;

    const summary = await fetchJSON('/api/summary');
    renderSummary(summary.cards || {});
    renderMetrics(summary.metrics || {});

    const recommendations = await fetchJSON('/api/recommendations?limit=20');
    renderRecommendations(recommendations || []);

    const topItems = await fetchJSON('/api/top-items?limit=10');
    renderTopItems(topItems || []);
  } catch (error) {
    statusText.textContent = 'Could not connect to backend';
    console.error(error);
  }
}

runPipelineBtn.addEventListener('click', async () => {
  runPipelineBtn.disabled = true;
  runPipelineBtn.textContent = 'Running...';
  try {
    await fetchJSON('/api/run-pipeline', { method: 'POST' });
    await loadDashboard();
    alert('Pipeline finished successfully. Dashboard refreshed.');
  } catch (error) {
    alert('Pipeline run failed. Check terminal logs.');
    console.error(error);
  } finally {
    runPipelineBtn.disabled = false;
    runPipelineBtn.textContent = 'Run Pipeline';
  }
});

loadDashboard();
