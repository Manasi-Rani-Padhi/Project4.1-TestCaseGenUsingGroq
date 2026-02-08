// JavaScript for Test Case Generator

let currentFileName = '';

// Check API status on page load
document.addEventListener('DOMContentLoaded', function() {
    checkAPIStatus();
});

// Check API status
async function checkAPIStatus() {
    try {
        const response = await fetch('/health');
        const data = await response.json();
        
        const statusElement = document.getElementById('api-status');
        if (data.api_available) {
            statusElement.className = 'badge bg-success';
            statusElement.innerHTML = '<i class="fas fa-circle me-1"></i>API Connected';
        } else {
            statusElement.className = 'badge bg-danger';
            statusElement.innerHTML = '<i class="fas fa-circle me-1"></i>API Disconnected';
        }
    } catch (error) {
        console.error('Failed to check API status:', error);
        const statusElement = document.getElementById('api-status');
        statusElement.className = 'badge bg-warning';
        statusElement.innerHTML = '<i class="fas fa-exclamation-triangle me-1"></i>API Unknown';
    }
}

// Handle form submission
document.getElementById('test-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const query = document.getElementById('query').value.trim();
    const context = document.getElementById('context').value.trim();
    
    if (!query) {
        showError('Please enter a requirement description');
        return;
    }
    
    await generateTestCases(query, context);
});

// Generate test cases
async function generateTestCases(query, context) {
    showLoading();
    
    try {
        const response = await fetch('/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ query, context })
        });
        
        const data = await response.json();
        
        if (response.ok && data.success) {
            currentFileName = data.filename;
            displayTestCases(data.test_cases);
            showDownloadButton();
        } else {
            showError(data.error || 'Failed to generate test cases');
        }
    } catch (error) {
        console.error('Error generating test cases:', error);
        showError('Network error. Please try again.');
    }
}

// Display test cases
function displayTestCases(testCases) {
    hideAllStates();
    
    // Update summary statistics
    updateSummary(testCases.summary);
    
    // Generate test cases HTML
    const accordion = document.getElementById('testCasesAccordion');
    accordion.innerHTML = '';
    
    testCases.test_cases.forEach((testCase, index) => {
        const testCaseHTML = createTestCaseHTML(testCase, index);
        accordion.innerHTML += testCaseHTML;
    });
    
    document.getElementById('results').style.display = 'block';
    document.getElementById('results').classList.add('fade-in');
}

// Update summary statistics
function updateSummary(summary) {
    document.getElementById('total-cases').textContent = summary.total_test_cases;
    document.getElementById('high-priority').textContent = summary.by_priority.High || 0;
    document.getElementById('functional-tests').textContent = summary.by_type.Functional || 0;
}

// Create HTML for a single test case
function createTestCaseHTML(testCase, index) {
    const priorityClass = getPriorityClass(testCase.priority);
    const typeClass = getTypeClass(testCase.test_type);
    
    let preconditionsHTML = '';
    if (testCase.preconditions && testCase.preconditions.length > 0) {
        preconditionsHTML = `
            <div class="preconditions">
                <strong>Preconditions:</strong>
                <ul class="mb-0 mt-1">
                    ${testCase.preconditions.map(pc => `<li>${pc}</li>`).join('')}
                </ul>
            </div>
        `;
    }
    
    let stepsHTML = '';
    if (testCase.test_steps && testCase.test_steps.length > 0) {
        stepsHTML = testCase.test_steps.map(step => `
            <div class="test-step">
                <div class="step-action">
                    <span class="step-number">${step.step}</span>
                    <strong>Action:</strong> ${step.action}
                </div>
                ${step.expected_result ? `
                    <div class="step-expected ms-4">
                        <strong>Expected:</strong> ${step.expected_result}
                    </div>
                ` : ''}
            </div>
        `).join('');
    }
    
    return `
        <div class="accordion-item">
            <h2 class="accordion-header">
                <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" 
                        data-bs-target="#collapse${index}" aria-expanded="false" aria-controls="collapse${index}">
                    <div class="test-case-header">
                        <div>
                            <div class="test-case-title">${testCase.id}: ${testCase.title}</div>
                            <div class="test-case-meta">
                                <span class="badge ${priorityClass}">${testCase.priority}</span>
                                <span class="badge ${typeClass}">${testCase.test_type}</span>
                            </div>
                        </div>
                    </div>
                </button>
            </h2>
            <div id="collapse${index}" class="accordion-collapse collapse" 
                 aria-labelledby="heading${index}" data-bs-parent="#testCasesAccordion">
                <div class="accordion-body">
                    <p><strong>Description:</strong> ${testCase.description}</p>
                    
                    ${preconditionsHTML}
                    
                    ${stepsHTML ? `
                        <div class="test-steps">
                            <strong>Test Steps:</strong>
                            ${stepsHTML}
                        </div>
                    ` : ''}
                    
                    ${testCase.expected_result ? `
                        <div class="expected-result">
                            <strong>Expected Result:</strong> ${testCase.expected_result}
                        </div>
                    ` : ''}
                </div>
            </div>
        </div>
    `;
}

// Get CSS class for priority
function getPriorityClass(priority) {
    switch (priority?.toLowerCase()) {
        case 'high': return 'priority-high';
        case 'medium': return 'priority-medium';
        case 'low': return 'priority-low';
        default: return 'bg-secondary';
    }
}

// Get CSS class for test type
function getTypeClass(type) {
    switch (type?.toLowerCase()) {
        case 'functional': return 'bg-primary';
        case 'integration': return 'bg-info';
        case 'performance': return 'bg-warning';
        case 'security': return 'bg-danger';
        case 'ui': return 'bg-success';
        default: return 'bg-secondary';
    }
}

// Show loading state
function showLoading() {
    hideAllStates();
    document.getElementById('loading').style.display = 'block';
}

// Show error state
function showError(message) {
    hideAllStates();
    document.getElementById('error-message').textContent = message;
    document.getElementById('error').style.display = 'block';
    document.getElementById('error').classList.add('fade-in');
}

// Hide all states
function hideAllStates() {
    document.getElementById('loading').style.display = 'none';
    document.getElementById('error').style.display = 'none';
    document.getElementById('empty-state').style.display = 'none';
    document.getElementById('results').style.display = 'none';
}

// Show download button
function showDownloadButton() {
    const downloadSection = document.getElementById('download-section');
    downloadSection.style.display = 'block';
}

// Handle download button click
document.getElementById('download-btn').addEventListener('click', function() {
    if (currentFileName) {
        window.open(`/download/${currentFileName}`, '_blank');
    }
});

// Add auto-resize to textareas
document.querySelectorAll('textarea').forEach(textarea => {
    textarea.addEventListener('input', function() {
        this.style.height = 'auto';
        this.style.height = this.scrollHeight + 'px';
    });
});

// Add keyboard shortcuts
document.addEventListener('keydown', function(e) {
    // Ctrl/Cmd + Enter to submit form
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        const form = document.getElementById('test-form');
        const query = document.getElementById('query').value.trim();
        
        if (query && document.activeElement.tagName !== 'BUTTON') {
            e.preventDefault();
            form.dispatchEvent(new Event('submit'));
        }
    }
    
    // Escape to clear results
    if (e.key === 'Escape') {
        hideAllStates();
        document.getElementById('empty-state').style.display = 'block';
    }
});

// Add smooth scrolling
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});