// Impact Reporter JavaScript

const API_BASE = '/api';

// Form submission
document.getElementById('impactForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const orderId = document.getElementById('orderId').value.trim();
    const productName = document.getElementById('impactProductName').value.trim();
    const quantity = parseInt(document.getElementById('quantity').value);
    
    if (!orderId || !productName || !quantity || isNaN(quantity) || quantity <= 0) {
        showImpactError('Please fill in all required fields with valid values');
        return;
    }
    
    await generateImpactReport(orderId, productName, quantity);
});

async function generateImpactReport(orderId, productName, quantity) {
    const loadingSpinner = document.getElementById('impactLoadingSpinner');
    const errorMessage = document.getElementById('impactErrorMessage');
    const successMessage = document.getElementById('impactSuccessMessage');
    const resultsSection = document.getElementById('impactResultsSection');
    
    // Clear previous results
    errorMessage.style.display = 'none';
    successMessage.style.display = 'none';
    resultsSection.style.display = 'none';
    
    // Show loading
    loadingSpinner.style.display = 'block';
    
    try {
        const response = await fetch(`${API_BASE}/impact/generate`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                order_id: orderId,
                product_name: productName,
                quantity: quantity
            })
        });
        
        const data = await response.json();
        loadingSpinner.style.display = 'none';
        
        if (data.success) {
            displayImpactResults(data);
            showImpactSuccess('Impact report generated successfully!');
            resultsSection.style.display = 'block';
            loadImpactHistory(); // Refresh history
            setTimeout(() => {
                resultsSection.scrollIntoView({ behavior: 'smooth' });
            }, 100);
        } else {
            showImpactError(data.error || 'Failed to generate impact report');
        }
    } catch (error) {
        loadingSpinner.style.display = 'none';
        showImpactError(`Error: ${error.message}`);
    }
}

function displayImpactResults(data) {
    const plasticSaved = parseFloat(data.plastic_saved_kg || 0);
    const carbonAvoided = parseFloat(data.carbon_avoided_kg || 0);
    
    // Plastic Saved
    document.getElementById('plasticSaved').textContent = plasticSaved.toFixed(2);
    
    // Carbon Avoided
    document.getElementById('carbonAvoided').textContent = carbonAvoided.toFixed(2);
    
    // Trees Helped (rough estimate: 1 tree = 21kg CO2 per year)
    const treesHelped = (carbonAvoided / 21).toFixed(1);
    document.getElementById('treesHelped').textContent = treesHelped;
    
    // Impact Statement
    document.getElementById('impactStatement').textContent = data.impact_statement || 'No statement generated';
}

function showImpactError(message) {
    const errorMessage = document.getElementById('impactErrorMessage');
    errorMessage.textContent = '⚠️ ' + message;
    errorMessage.style.display = 'flex';
    document.getElementById('impactSuccessMessage').style.display = 'none';
    setTimeout(() => {
        errorMessage.scrollIntoView({ behavior: 'smooth' });
    }, 100);
}

function showImpactSuccess(message) {
    const successMessage = document.getElementById('impactSuccessMessage');
    successMessage.textContent = '✓ ' + message;
    successMessage.style.display = 'flex';
    document.getElementById('impactErrorMessage').style.display = 'none';
}

function resetImpactForm() {
    document.getElementById('impactForm').reset();
    document.getElementById('impactResultsSection').style.display = 'none';
    document.getElementById('impactErrorMessage').style.display = 'none';
    document.getElementById('impactSuccessMessage').style.display = 'none';
}

async function loadImpactHistory() {
    try {
        const response = await fetch(`${API_BASE}/impact/history?page=1&limit=10`);
        const data = await response.json();
        
        if (data.success && data.reports.length > 0) {
            displayImpactHistory(data.reports);
        } else {
            document.getElementById('impactHistoryContainer').innerHTML = '<p style="color: var(--text-secondary); text-align: center; padding: 2rem;">No impact reports yet. Generate your first report!</p>';
        }
    } catch (error) {
        console.error('Error loading history:', error);
        document.getElementById('impactHistoryContainer').innerHTML = '<p style="color: var(--danger);">Failed to load history.</p>';
    }
}

function displayImpactHistory(reports) {
    let html = `
        <table class="history-table">
            <thead>
                <tr>
                    <th>Order ID</th>
                    <th>Product Name</th>
                    <th>Qty</th>
                    <th>Plastic Saved</th>
                    <th>Carbon Avoided</th>
                    <th>Date</th>
                </tr>
            </thead>
            <tbody>
    `;
    
    reports.forEach(report => {
        const date = new Date(report.created_at).toLocaleDateString();
        html += `
            <tr>
                <td><span class="badge badge-success">${escapeHtml(report.order_id)}</span></td>
                <td>${escapeHtml(report.product_name)}</td>
                <td>${report.quantity}</td>
                <td>${parseFloat(report.plastic_saved_kg).toFixed(2)} kg</td>
                <td>${parseFloat(report.carbon_avoided_kg).toFixed(2)} kg CO₂</td>
                <td>${date}</td>
            </tr>
        `;
    });
    
    html += `
            </tbody>
        </table>
    `;
    
    document.getElementById('impactHistoryContainer').innerHTML = html;
}

function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return String(text).replace(/[&<>"']/g, m => map[m]);
}

// Load history on page load
document.addEventListener('DOMContentLoaded', () => {
    loadImpactHistory();
});
