// Category Generator JavaScript

const API_BASE = '/api';

// Form submission
document.getElementById('categoryForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const productName = document.getElementById('productName').value.trim();
    const productDescription = document.getElementById('productDescription').value.trim();
    
    if (!productName || !productDescription) {
        showError('Please fill in all required fields');
        return;
    }
    
    await generateCategories(productName, productDescription);
});

async function generateCategories(productName, productDescription) {
    const loadingSpinner = document.getElementById('loadingSpinner');
    const errorMessage = document.getElementById('errorMessage');
    const successMessage = document.getElementById('successMessage');
    const resultsSection = document.getElementById('resultsSection');
    
    // Clear previous results
    errorMessage.style.display = 'none';
    successMessage.style.display = 'none';
    resultsSection.style.display = 'none';
    
    // Show loading
    loadingSpinner.style.display = 'block';
    
    try {
        const response = await fetch(`${API_BASE}/categories/generate`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                product_name: productName,
                product_description: productDescription
            })
        });
        
        const data = await response.json();
        loadingSpinner.style.display = 'none';
        
        if (data.success) {
            displayResults(data);
            showSuccess('Categories generated successfully!');
            resultsSection.style.display = 'block';
            loadHistory(); // Refresh history
            setTimeout(() => {
                resultsSection.scrollIntoView({ behavior: 'smooth' });
            }, 100);
        } else {
            showError(data.error || 'Failed to generate categories');
        }
    } catch (error) {
        loadingSpinner.style.display = 'none';
        showError(`Error: ${error.message}`);
    }
}

function displayResults(data) {
    // Primary Category
    document.getElementById('primaryCategory').textContent = data.primary_category || '--';
    
    // Sub-Category
    document.getElementById('subCategory').textContent = data.sub_category || '--';
    
    // SEO Tags
    const tagsContainer = document.getElementById('seoTags');
    tagsContainer.innerHTML = '';
    if (data.seo_tags && Array.isArray(data.seo_tags)) {
        data.seo_tags.forEach(tag => {
            const tagElement = document.createElement('span');
            tagElement.className = 'tag';
            tagElement.textContent = tag;
            tagsContainer.appendChild(tagElement);
        });
    }
    
    // Sustainability Filters
    const filtersContainer = document.getElementById('sustainabilityFilters');
    filtersContainer.innerHTML = '';
    if (data.sustainability_filters && Array.isArray(data.sustainability_filters)) {
        data.sustainability_filters.forEach(filter => {
            const filterElement = document.createElement('span');
            filterElement.className = 'filter';
            filterElement.textContent = filter;
            filtersContainer.appendChild(filterElement);
        });
    }
}

function showError(message) {
    const errorMessage = document.getElementById('errorMessage');
    errorMessage.textContent = '⚠️ ' + message;
    errorMessage.style.display = 'flex';
    document.getElementById('successMessage').style.display = 'none';
    setTimeout(() => {
        errorMessage.scrollIntoView({ behavior: 'smooth' });
    }, 100);
}

function showSuccess(message) {
    const successMessage = document.getElementById('successMessage');
    successMessage.textContent = '✓ ' + message;
    successMessage.style.display = 'flex';
    document.getElementById('errorMessage').style.display = 'none';
}

function resetForm() {
    document.getElementById('categoryForm').reset();
    document.getElementById('resultsSection').style.display = 'none';
    document.getElementById('errorMessage').style.display = 'none';
    document.getElementById('successMessage').style.display = 'none';
}

async function loadHistory() {
    try {
        const response = await fetch(`${API_BASE}/categories/history?page=1&limit=10`);
        const data = await response.json();
        
        if (data.success && data.products.length > 0) {
            displayHistory(data.products);
        } else {
            document.getElementById('historyContainer').innerHTML = '<p style="color: var(--text-secondary); text-align: center; padding: 2rem;">No product history yet. Generate your first category!</p>';
        }
    } catch (error) {
        console.error('Error loading history:', error);
        document.getElementById('historyContainer').innerHTML = '<p style="color: var(--danger);">Failed to load history.</p>';
    }
}

function displayHistory(products) {
    let html = `
        <table class="history-table">
            <thead>
                <tr>
                    <th>Product Name</th>
                    <th>Primary Category</th>
                    <th>Sub-Category</th>
                    <th>Tags</th>
                    <th>Date</th>
                </tr>
            </thead>
            <tbody>
    `;
    
    products.forEach(product => {
        const date = new Date(product.created_at).toLocaleDateString();
        html += `
            <tr>
                <td>${escapeHtml(product.product_name)}</td>
                <td><span class="badge badge-success">${escapeHtml(product.primary_category)}</span></td>
                <td>${escapeHtml(product.sub_category)}</td>
                <td>${product.seo_tags.length} tags</td>
                <td>${date}</td>
            </tr>
        `;
    });
    
    html += `
            </tbody>
        </table>
    `;
    
    document.getElementById('historyContainer').innerHTML = html;
}

function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, m => map[m]);
}

// Load history on page load
document.addEventListener('DOMContentLoaded', () => {
    loadHistory();
});
