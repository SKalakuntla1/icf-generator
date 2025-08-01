// ReplitProjectCreator Web Interface JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Initialize the application
    initializeApp();
});

function initializeApp() {
    // Set up form submission handler
    const projectForm = document.getElementById('projectForm');
    if (projectForm) {
        projectForm.addEventListener('submit', handleFormSubmission);
    }
    
    // Load existing files on page load
    loadFiles();
}

async function handleFormSubmission(event) {
    event.preventDefault();
    
    // Show loading spinner
    showLoadingSpinner();
    
    // Get form data
    const formData = new FormData(event.target);
    const projectData = {
        project_name: formData.get('projectName'),
        language: formData.get('language'),
        project_type: formData.get('projectType'),
        description: formData.get('description')
    };
    
    try {
        // Send request to generate project plan
        const response = await fetch('/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(projectData)
        });
        
        const result = await response.json();
        
        if (response.ok) {
            showSuccessResult(result);
            // Refresh the files list
            loadFiles();
        } else {
            showErrorResult(result.error || 'An error occurred while generating the project plan.');
        }
        
    } catch (error) {
        console.error('Error:', error);
        showErrorResult('Network error. Please check your connection and try again.');
    } finally {
        hideLoadingSpinner();
    }
}

function showLoadingSpinner() {
    const spinner = document.getElementById('loadingSpinner');
    if (spinner) {
        spinner.style.display = 'flex';
    }
}

function hideLoadingSpinner() {
    const spinner = document.getElementById('loadingSpinner');
    if (spinner) {
        spinner.style.display = 'none';
    }
}

function showSuccessResult(result) {
    const resultsSection = document.getElementById('resultsSection');
    const resultsContent = document.getElementById('resultsContent');
    
    if (resultsSection && resultsContent) {
        resultsContent.innerHTML = `
            <div class="success-message">
                <h3><i class="fas fa-check-circle"></i> ${result.message}</h3>
                <p>Your comprehensive planning prompt has been generated and saved successfully!</p>
            </div>
            
            <div class="prompt-preview">
                <h4>Prompt Preview:</h4>
                <p>${result.prompt_preview}</p>
                <p><strong>Total length:</strong> ${result.prompt_length} characters</p>
            </div>
            
            <div class="file-actions">
                <button class="btn btn-primary" onclick="downloadFile('${result.filename.split('/').pop()}')">
                    <i class="fas fa-download"></i>
                    Download Prompt File
                </button>
                <button class="btn btn-secondary" onclick="viewFile('${result.filename.split('/').pop()}')">
                    <i class="fas fa-eye"></i>
                    View Full Content
                </button>
            </div>
            
            <div style="margin-top: 20px; padding: 15px; background: #e8f4fd; border-radius: 10px; border-left: 4px solid #2196f3;">
                <h4><i class="fas fa-info-circle"></i> Next Steps:</h4>
                <ul style="margin: 10px 0; padding-left: 20px;">
                    <li>Review the generated planning prompt</li>
                    <li>Edit it to add specific requirements or preferences</li>
                    <li>Use it with any AI service (OpenAI, Claude, etc.)</li>
                    <li>The AI will generate a comprehensive project plan with requirements, architecture, roadmap, and implementation guidelines</li>
                </ul>
            </div>
        `;
        
        resultsSection.style.display = 'block';
        
        // Scroll to results
        resultsSection.scrollIntoView({ behavior: 'smooth' });
    }
}

function showErrorResult(errorMessage) {
    const resultsSection = document.getElementById('resultsSection');
    const resultsContent = document.getElementById('resultsContent');
    
    if (resultsSection && resultsContent) {
        resultsContent.innerHTML = `
            <div style="background: linear-gradient(135deg, #dc3545, #c82333); color: white; padding: 20px; border-radius: 10px;">
                <h3><i class="fas fa-exclamation-triangle"></i> Error</h3>
                <p>${errorMessage}</p>
            </div>
        `;
        
        resultsSection.style.display = 'block';
        resultsSection.scrollIntoView({ behavior: 'smooth' });
    }
}

async function loadFiles() {
    try {
        const response = await fetch('/files');
        const result = await response.json();
        
        if (response.ok) {
            displayFiles(result.files);
        } else {
            console.error('Error loading files:', result.error);
        }
    } catch (error) {
        console.error('Error:', error);
    }
}

function displayFiles(files) {
    const filesSection = document.getElementById('filesSection');
    const filesContent = document.getElementById('filesContent');
    
    if (filesSection && filesContent) {
        if (files.length === 0) {
            filesContent.innerHTML = `
                <div style="text-align: center; padding: 40px; color: #666;">
                    <i class="fas fa-folder-open" style="font-size: 3rem; margin-bottom: 20px; opacity: 0.5;"></i>
                    <h3>No generated prompts yet</h3>
                    <p>Create your first project plan using the form above!</p>
                </div>
            `;
        } else {
            const filesList = files.map(file => `
                <div class="file-item">
                    <div class="file-info">
                        <div class="file-name">${file.name}</div>
                        <div class="file-size">${formatFileSize(file.size)}</div>
                    </div>
                    <div class="file-actions">
                        <button class="btn btn-small btn-secondary" onclick="viewFile('${file.name}')">
                            <i class="fas fa-eye"></i>
                            View
                        </button>
                        <button class="btn btn-small btn-primary" onclick="downloadFile('${file.name}')">
                            <i class="fas fa-download"></i>
                            Download
                        </button>
                    </div>
                </div>
            `).join('');
            
            filesContent.innerHTML = `
                <div class="file-list">
                    ${filesList}
                </div>
            `;
        }
        
        filesSection.style.display = 'block';
    }
}

function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}

async function downloadFile(filename) {
    try {
        window.open(`/download/${filename}`, '_blank');
    } catch (error) {
        console.error('Error downloading file:', error);
        alert('Error downloading file. Please try again.');
    }
}

async function viewFile(filename) {
    try {
        const response = await fetch(`/view/${filename}`);
        const result = await response.json();
        
        if (response.ok) {
            showFileModal(filename, result.content);
        } else {
            alert('Error loading file content: ' + (result.error || 'Unknown error'));
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error loading file content. Please try again.');
    }
}

function showFileModal(filename, content) {
    const modal = document.getElementById('fileModal');
    const modalTitle = document.getElementById('modalTitle');
    const modalContent = document.getElementById('modalContent');
    
    if (modal && modalTitle && modalContent) {
        modalTitle.textContent = filename;
        modalContent.textContent = content;
        modal.style.display = 'flex';
        
        // Prevent body scroll when modal is open
        document.body.style.overflow = 'hidden';
    }
}

function closeModal() {
    const modal = document.getElementById('fileModal');
    if (modal) {
        modal.style.display = 'none';
        // Restore body scroll
        document.body.style.overflow = 'auto';
    }
}

// Close modal when clicking outside of it
document.addEventListener('click', function(event) {
    const modal = document.getElementById('fileModal');
    if (modal && event.target === modal) {
        closeModal();
    }
});

// Close modal with Escape key
document.addEventListener('keydown', function(event) {
    if (event.key === 'Escape') {
        closeModal();
    }
});

// Utility function to show notifications
function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.innerHTML = `
        <div style="
            position: fixed;
            top: 20px;
            right: 20px;
            background: ${type === 'success' ? '#28a745' : type === 'error' ? '#dc3545' : '#17a2b8'};
            color: white;
            padding: 15px 20px;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
            z-index: 1001;
            max-width: 300px;
            animation: slideIn 0.3s ease;
        ">
            <i class="fas fa-${type === 'success' ? 'check-circle' : type === 'error' ? 'exclamation-triangle' : 'info-circle'}"></i>
            ${message}
        </div>
    `;
    
    document.body.appendChild(notification);
    
    // Remove notification after 3 seconds
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => {
            if (notification.parentNode) {
                notification.parentNode.removeChild(notification);
            }
        }, 300);
    }, 3000);
}

// Add CSS animations for notifications
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from { transform: translateX(100%); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
    }
    
    @keyframes slideOut {
        from { transform: translateX(0); opacity: 1; }
        to { transform: translateX(100%); opacity: 0; }
    }
`;
document.head.appendChild(style); 