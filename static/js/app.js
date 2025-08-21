// Virtual Try-On App JavaScript

class VirtualTryOnApp {
    constructor() {
        this.uploadedFile = null;
        this.uploadedFilePath = null;
        this.currentRegion = 'upper';
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.updateExamplePrompts();
        this.setupRangeSliders();
    }

    setupEventListeners() {
        // File upload
        const uploadZone = document.getElementById('uploadZone');
        const fileInput = document.getElementById('imageUpload');
        
        uploadZone.addEventListener('click', () => fileInput.click());
        uploadZone.addEventListener('dragover', this.handleDragOver.bind(this));
        uploadZone.addEventListener('dragleave', this.handleDragLeave.bind(this));
        uploadZone.addEventListener('drop', this.handleDrop.bind(this));
        
        fileInput.addEventListener('change', this.handleFileSelect.bind(this));
        
        // Region selection
        document.querySelectorAll('input[name="region"]').forEach(radio => {
            radio.addEventListener('change', this.handleRegionChange.bind(this));
        });
        
        // Mask preview
        document.getElementById('previewMaskBtn').addEventListener('click', this.previewMask.bind(this));
        
        // Generate button
        document.getElementById('generateBtn').addEventListener('click', this.generateTryOn.bind(this));
        
        // Download button
        document.getElementById('downloadBtn').addEventListener('click', this.downloadResult.bind(this));
        
        // Example prompts (will be set up dynamically)
        this.setupExamplePrompts();
    }

    setupRangeSliders() {
        const stepsSlider = document.getElementById('steps');
        const guidanceSlider = document.getElementById('guidance');
        const stepsValue = document.getElementById('stepsValue');
        const guidanceValue = document.getElementById('guidanceValue');
        
        stepsSlider.addEventListener('input', () => {
            stepsValue.textContent = stepsSlider.value;
        });
        
        guidanceSlider.addEventListener('input', () => {
            guidanceValue.textContent = guidanceSlider.value;
        });
    }

    handleDragOver(e) {
        e.preventDefault();
        document.getElementById('uploadZone').classList.add('dragover');
    }

    handleDragLeave(e) {
        e.preventDefault();
        document.getElementById('uploadZone').classList.remove('dragover');
    }

    handleDrop(e) {
        e.preventDefault();
        document.getElementById('uploadZone').classList.remove('dragover');
        
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            this.processFile(files[0]);
        }
    }

    handleFileSelect(e) {
        const file = e.target.files[0];
        if (file) {
            this.processFile(file);
        }
    }

    async processFile(file) {
        // Validate file type
        if (!file.type.startsWith('image/')) {
            this.showAlert('Please select a valid image file.', 'warning');
            return;
        }

        // Validate file size (10MB max)
        if (file.size > 10 * 1024 * 1024) {
            this.showAlert('File size must be less than 10MB.', 'warning');
            return;
        }

        this.uploadedFile = file;
        
        // Show preview
        this.showImagePreview(file);
        
        // Upload file
        await this.uploadFile(file);
        
        // Enable controls
        this.enableControls();
    }

    showImagePreview(file) {
        const reader = new FileReader();
        reader.onload = (e) => {
            const preview = document.getElementById('imagePreview');
            const img = document.getElementById('previewImg');
            
            img.src = e.target.result;
            preview.style.display = 'block';
            preview.classList.add('fade-in');
        };
        reader.readAsDataURL(file);
    }

    async uploadFile(file) {
        try {
            const formData = new FormData();
            formData.append('file', file);
            
            const response = await fetch('/api/tryon/upload', {
                method: 'POST',
                body: formData
            });
            
            const result = await response.json();
            
            if (result.success) {
                this.uploadedFilePath = result.file_path;
                this.showAlert('Image uploaded successfully!', 'success');
            } else {
                throw new Error(result.message || 'Upload failed');
            }
        } catch (error) {
            console.error('Upload error:', error);
            this.showAlert('Failed to upload image. Please try again.', 'danger');
        }
    }

    enableControls() {
        document.getElementById('previewMaskBtn').disabled = false;
        this.updateGenerateButton();
    }

    updateGenerateButton() {
        const generateBtn = document.getElementById('generateBtn');
        const prompt = document.getElementById('clothingPrompt').value.trim();
        
        if (this.uploadedFilePath && prompt) {
            generateBtn.disabled = false;
        } else {
            generateBtn.disabled = true;
        }
    }

    handleRegionChange(e) {
        this.currentRegion = e.target.value;
        this.updateExamplePrompts();
    }

    updateExamplePrompts() {
        const examplePromptsContainer = document.getElementById('examplePrompts');
        
        const upperPrompts = [
            'An elegant black blazer',
            'A casual denim jacket',
            'A colorful Hawaiian shirt',
            'A formal white dress shirt',
            'A cozy knit sweater'
        ];
        
        const lowerPrompts = [
            'Dark blue jeans',
            'A flowing maxi skirt',
            'Formal black trousers',
            'Casual khaki shorts',
            'A pleated midi skirt'
        ];
        
        const prompts = this.currentRegion === 'upper' ? upperPrompts : lowerPrompts;
        
        examplePromptsContainer.innerHTML = prompts.map(prompt => 
            `<span class="example-prompt" onclick="app.selectExamplePrompt('${prompt}')">${prompt}</span>`
        ).join('');
    }

    setupExamplePrompts() {
        // Enable real-time validation for generate button
        document.getElementById('clothingPrompt').addEventListener('input', this.updateGenerateButton.bind(this));
    }

    selectExamplePrompt(prompt) {
        document.getElementById('clothingPrompt').value = prompt;
        this.updateGenerateButton();
    }

    async previewMask() {
        if (!this.uploadedFilePath) {
            this.showAlert('Please upload an image first.', 'warning');
            return;
        }

        try {
            const response = await fetch(`/api/tryon/mask-preview?file_path=${encodeURIComponent(this.uploadedFilePath)}&region=${this.currentRegion}`);
            
            if (response.ok) {
                const blob = await response.blob();
                const imageUrl = URL.createObjectURL(blob);
                
                // Show mask in modal
                document.getElementById('maskImage').src = imageUrl;
                const modal = new bootstrap.Modal(document.getElementById('maskModal'));
                modal.show();
            } else {
                throw new Error('Failed to generate mask preview');
            }
        } catch (error) {
            console.error('Mask preview error:', error);
            this.showAlert('Failed to generate mask preview.', 'danger');
        }
    }

    async generateTryOn() {
        if (!this.uploadedFilePath) {
            this.showAlert('Please upload an image first.', 'warning');
            return;
        }

        const prompt = document.getElementById('clothingPrompt').value.trim();
        if (!prompt) {
            this.showAlert('Please enter a clothing description.', 'warning');
            return;
        }

        // Show loading state
        this.showLoadingState();

        try {
            const formData = new FormData();
            formData.append('file_path', this.uploadedFilePath);
            formData.append('prompt', prompt);
            formData.append('region', this.currentRegion);
            formData.append('negative_prompt', document.getElementById('negativePrompt').value);
            formData.append('steps', document.getElementById('steps').value);
            formData.append('guidance_scale', document.getElementById('guidance').value);

            const response = await fetch('/api/tryon/process', {
                method: 'POST',
                body: formData
            });

            const result = await response.json();

            if (result.success) {
                this.showResults(result);
            } else {
                throw new Error(result.message || 'Generation failed');
            }
        } catch (error) {
            console.error('Generation error:', error);
            this.showAlert('Failed to generate try-on. Please try again.', 'danger');
            this.hideLoadingState();
        }
    }

    showLoadingState() {
        document.getElementById('defaultState').style.display = 'none';
        document.getElementById('resultsDisplay').style.display = 'none';
        document.getElementById('loadingState').style.display = 'block';
        
        // Simulate progress
        let progress = 0;
        const progressBar = document.getElementById('progressBar');
        const loadingText = document.getElementById('loadingText');
        
        const messages = [
            'Processing your image...',
            'Generating clothing mask...',
            'Creating your new look...',
            'Finalizing results...'
        ];
        
        const interval = setInterval(() => {
            progress += Math.random() * 20;
            if (progress > 90) progress = 90;
            
            progressBar.style.width = `${progress}%`;
            
            const messageIndex = Math.floor(progress / 25);
            if (messages[messageIndex]) {
                loadingText.textContent = messages[messageIndex];
            }
        }, 500);
        
        // Store interval for cleanup
        this.progressInterval = interval;
    }

    hideLoadingState() {
        if (this.progressInterval) {
            clearInterval(this.progressInterval);
        }
        document.getElementById('loadingState').style.display = 'none';
    }

    showResults(result) {
        this.hideLoadingState();
        
        // Show result image
        const resultImage = document.getElementById('resultImage');
        resultImage.src = `/${result.result_image_path}`;
        
        // Store paths for download and mask viewing
        this.resultImagePath = result.result_image_path;
        this.maskImagePath = result.mask_image_path;
        
        // Show processing time
        document.getElementById('processingTime').textContent = 
            `Processing completed in ${result.processing_time.toFixed(2)} seconds`;
        
        // Show results
        document.getElementById('resultsDisplay').style.display = 'block';
        document.getElementById('resultsDisplay').classList.add('slide-up');
        
        this.showAlert('Virtual try-on completed successfully!', 'success');
    }

    async downloadResult() {
        if (!this.resultImagePath) {
            this.showAlert('No result to download.', 'warning');
            return;
        }

        try {
            const response = await fetch(`/${this.resultImagePath}`);
            const blob = await response.blob();
            
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = 'virtual_tryon_result.png';
            document.body.appendChild(a);
            a.click();
            document.body.removeChild(a);
            URL.revokeObjectURL(url);
            
            this.showAlert('Result downloaded successfully!', 'success');
        } catch (error) {
            console.error('Download error:', error);
            this.showAlert('Failed to download result.', 'danger');
        }
    }

    showAlert(message, type = 'info') {
        // Remove existing alerts
        const existingAlerts = document.querySelectorAll('.alert-floating');
        existingAlerts.forEach(alert => alert.remove());
        
        // Create new alert
        const alertDiv = document.createElement('div');
        alertDiv.className = `alert alert-${type} alert-floating fade-in`;
        alertDiv.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            z-index: 9999;
            min-width: 300px;
            box-shadow: 0 8px 16px rgba(0,0,0,0.15);
        `;
        
        alertDiv.innerHTML = `
            <div class="d-flex align-items-center">
                <i class="fas fa-${this.getAlertIcon(type)} me-2"></i>
                ${message}
                <button type="button" class="btn-close ms-auto" onclick="this.parentElement.parentElement.remove()"></button>
            </div>
        `;
        
        document.body.appendChild(alertDiv);
        
        // Auto remove after 5 seconds
        setTimeout(() => {
            if (alertDiv.parentElement) {
                alertDiv.remove();
            }
        }, 5000);
    }

    getAlertIcon(type) {
        const icons = {
            success: 'check-circle',
            danger: 'exclamation-circle',
            warning: 'exclamation-triangle',
            info: 'info-circle'
        };
        return icons[type] || 'info-circle';
    }
}

// Initialize app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.app = new VirtualTryOnApp();
});

// Handle mask modal
document.addEventListener('DOMContentLoaded', () => {
    const maskModal = document.getElementById('maskModal');
    if (maskModal) {
        maskModal.addEventListener('show.bs.modal', () => {
            if (window.app && window.app.maskImagePath) {
                document.getElementById('maskImage').src = `/${window.app.maskImagePath}`;
            }
        });
    }
});
