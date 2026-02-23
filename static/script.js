// Tab switching functionality
function switchTab(tabName) {
    // Hide all tab contents
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });
    
    // Remove active class from all buttons
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    
    // Show selected tab
    if (tabName === 'text') {
        document.getElementById('text-tab').classList.add('active');
        document.querySelectorAll('.tab-btn')[0].classList.add('active');
    } else {
        document.getElementById('url-tab').classList.add('active');
        document.querySelectorAll('.tab-btn')[1].classList.add('active');
    }
}

// Main analysis function
async function analyzeArticle() {
    const articleText = document.getElementById('article-text').value.trim();
    const articleUrl = document.getElementById('article-url').value.trim();
    
    // Validation
    if (!articleText && !articleUrl) {
        alert('Please provide either article text or a URL to analyze.');
        return;
    }
    
    // Show loading, hide results
    document.getElementById('loading').classList.remove('hidden');
    document.getElementById('results').classList.add('hidden');
    
    try {
        // Make API request
        const response = await fetch('/analyze', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                text: articleText,
                url: articleUrl
            })
        });
        
        if (!response.ok) {
            throw new Error('Analysis failed');
        }
        
        const data = await response.json();
        
        // Display results
        displayResults(data);
        
        // Hide loading, show results
        document.getElementById('loading').classList.add('hidden');
        document.getElementById('results').classList.remove('hidden');
        
        // Scroll to results
        document.getElementById('results').scrollIntoView({ 
            behavior: 'smooth', 
            block: 'start' 
        });
        
    } catch (error) {
        document.getElementById('loading').classList.add('hidden');
        alert('Error analyzing article. Please try again.');
        console.error('Error:', error);
    }
}

// Display analysis results
function displayResults(data) {
    // Update score
    const scoreValue = document.getElementById('score-value');
    const scoreRating = document.getElementById('score-rating');
    const scoreRecommendation = document.getElementById('score-recommendation');
    const scoreBar = document.getElementById('score-bar');
    const scoreCircle = document.getElementById('score-circle');
    
    // Animate score
    animateScore(0, data.credibility_score, scoreValue);
    
    scoreRating.textContent = data.rating;
    scoreRecommendation.textContent = data.recommendation;
    
    // Set score bar color and width
    scoreBar.style.width = data.credibility_score + '%';
    
    let barColor;
    if (data.credibility_score >= 80) {
        barColor = 'linear-gradient(90deg, #10b981, #059669)';
    } else if (data.credibility_score >= 60) {
        barColor = 'linear-gradient(90deg, #f59e0b, #d97706)';
    } else if (data.credibility_score >= 40) {
        barColor = 'linear-gradient(90deg, #f97316, #ea580c)';
    } else {
        barColor = 'linear-gradient(90deg, #ef4444, #dc2626)';
    }
    
    scoreBar.style.background = barColor;
    scoreCircle.style.borderColor = data.color;
    scoreRating.style.color = data.color;
    
    // Update warnings
    const warningsList = document.getElementById('warnings-list');
    warningsList.innerHTML = '';
    
    if (data.warnings.length === 0) {
        warningsList.innerHTML = '<li style="color: #10b981;">✓ No major concerns detected</li>';
    } else {
        data.warnings.forEach(warning => {
            const li = document.createElement('li');
            li.textContent = warning;
            warningsList.appendChild(li);
        });
    }
    
    // Update positive indicators
    const positiveList = document.getElementById('positive-list');
    positiveList.innerHTML = '';
    
    if (data.positive_indicators.length === 0) {
        positiveList.innerHTML = '<li style="color: #ef4444;">No positive indicators found</li>';
    } else {
        data.positive_indicators.forEach(indicator => {
            const li = document.createElement('li');
            li.textContent = indicator;
            positiveList.appendChild(li);
        });
    }
    
    // Update summary
    document.getElementById('summary-text').textContent = data.summary;
    document.getElementById('word-count').textContent = data.word_count;
    document.getElementById('analysis-date').textContent = data.analysis_date;
}

// Animate score counter
function animateScore(start, end, element) {
    const duration = 1500; // 1.5 seconds
    const increment = (end - start) / (duration / 16); // 60fps
    let current = start;
    
    const timer = setInterval(() => {
        current += increment;
        if ((increment > 0 && current >= end) || (increment < 0 && current <= end)) {
            current = end;
            clearInterval(timer);
        }
        element.textContent = Math.round(current);
    }, 16);
}

// Load tips on page load
async function loadTips() {
    try {
        const response = await fetch('/tips');
        const data = await response.json();
        
        const tipsGrid = document.getElementById('tips-grid');
        tipsGrid.innerHTML = '';
        
        data.tips.forEach((tip, index) => {
            const tipCard = document.createElement('div');
            tipCard.className = 'tip-card';
            tipCard.innerHTML = `<strong>${index + 1}.</strong> ${tip}`;
            tipsGrid.appendChild(tipCard);
        });
    } catch (error) {
        console.error('Error loading tips:', error);
    }
}

// Example article for demo
function loadExample() {
    const exampleText = `Scientists at the University of Cambridge have discovered a new method for detecting early signs of Alzheimer's disease using AI-powered brain scans. 
    
According to Dr. Sarah Johnson, lead researcher on the project, "This breakthrough could allow us to identify Alzheimer's up to 10 years before symptoms appear, giving patients more time to prepare and access early interventions."

The research, published in the journal Nature Medicine on January 15, 2026, involved analyzing brain scans from over 5,000 patients using machine learning algorithms. The AI system was able to detect subtle changes in brain structure that are invisible to the human eye.

Dr. Johnson emphasized that while the results are promising, the technology is still in early stages and requires further validation through clinical trials. The team plans to begin human trials later this year.

The research was funded by the National Institutes of Health and has been peer-reviewed by independent experts in the field.`;

    document.getElementById('article-text').value = exampleText;
    switchTab('text');
}

// Add enter key support for URL input
document.addEventListener('DOMContentLoaded', () => {
    loadTips();
    
    document.getElementById('article-url').addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            analyzeArticle();
        }
    });
    
    // Add example button (if you want to add it to HTML)
    // const exampleBtn = document.createElement('button');
    // exampleBtn.textContent = '📝 Load Example Article';
    // exampleBtn.onclick = loadExample;
    // exampleBtn.style.cssText = 'margin-top: 10px; padding: 10px; background: #6b7280; color: white; border: none; border-radius: 5px; cursor: pointer;';
    // document.querySelector('.input-section').appendChild(exampleBtn);
});

// Keyboard shortcut for analysis (Ctrl+Enter)
document.addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.key === 'Enter') {
        analyzeArticle();
    }
});
