from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import re
import requests
from datetime import datetime
from urllib.parse import urlparse
import json

app = Flask(__name__)
CORS(app)

# Known credible news sources (expandable)
CREDIBLE_SOURCES = {
    'bbc.com', 'reuters.com', 'apnews.com', 'npr.org', 'pbs.org',
    'nytimes.com', 'washingtonpost.com', 'theguardian.com', 'wsj.com',
    'cnn.com', 'abcnews.go.com', 'cbsnews.com', 'nbcnews.com'
}

# Fake news indicators (keywords and patterns)
FAKE_NEWS_INDICATORS = [
    'you won\'t believe', 'shocking', 'doctors hate', 'this one trick',
    'click here', 'must read', 'breaking:', 'urgent:', 'miracle cure',
    'they don\'t want you to know', 'secret revealed', 'what they\'re hiding'
]

EMOTIONAL_WORDS = [
    'outrageous', 'devastating', 'terrifying', 'incredible', 'unbelievable',
    'shocking', 'alarming', 'catastrophic', 'explosive', 'bombshell'
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze_article():
    data = request.json
    article_text = data.get('text', '')
    article_url = data.get('url', '')
    
    if not article_text and not article_url:
        return jsonify({'error': 'Please provide article text or URL'}), 400
    
    # Perform comprehensive analysis
    analysis_result = perform_analysis(article_text, article_url)
    
    return jsonify(analysis_result)

def perform_analysis(text, url):
    """
    Analyze article credibility using multiple factors
    """
    credibility_score = 100  # Start with perfect score
    warnings = []
    positive_indicators = []
    
    # 1. Source Domain Analysis
    if url:
        domain = extract_domain(url)
        if domain in CREDIBLE_SOURCES:
            positive_indicators.append(f"✓ Recognized credible source: {domain}")
        else:
            credibility_score -= 15
            warnings.append(f"⚠ Unknown or unverified news source: {domain}")
    
    # 2. Clickbait Detection
    clickbait_count = 0
    for indicator in FAKE_NEWS_INDICATORS:
        if indicator.lower() in text.lower():
            clickbait_count += 1
            credibility_score -= 10
    
    if clickbait_count > 0:
        warnings.append(f"⚠ Found {clickbait_count} clickbait phrase(s)")
    else:
        positive_indicators.append("✓ No obvious clickbait language detected")
    
    # 3. Emotional Language Analysis
    emotional_count = sum(1 for word in EMOTIONAL_WORDS if word.lower() in text.lower())
    if emotional_count > 3:
        credibility_score -= 15
        warnings.append(f"⚠ Excessive emotional language ({emotional_count} instances)")
    elif emotional_count == 0:
        positive_indicators.append("✓ Balanced, neutral tone")
    
    # 4. Source Citation Analysis
    has_quotes = '"' in text or '"' in text or '"' in text
    has_according_to = 'according to' in text.lower() or 'sources say' in text.lower()
    
    if has_quotes and has_according_to:
        positive_indicators.append("✓ Contains citations and attributed quotes")
        credibility_score += 5
    elif not has_quotes and not has_according_to:
        credibility_score -= 10
        warnings.append("⚠ Lacks clear source citations or quotes")
    
    # 5. All Caps Detection
    all_caps_count = len(re.findall(r'\b[A-Z]{4,}\b', text))
    if all_caps_count > 5:
        credibility_score -= 10
        warnings.append("⚠ Excessive use of ALL CAPS (sensationalism)")
    
    # 6. Exclamation Mark Overuse
    exclamation_count = text.count('!')
    if exclamation_count > 5:
        credibility_score -= 8
        warnings.append(f"⚠ Overuse of exclamation marks ({exclamation_count})")
    
    # 7. Article Length Analysis
    word_count = len(text.split())
    if word_count < 100:
        credibility_score -= 15
        warnings.append("⚠ Article too short - lacks depth and context")
    elif word_count > 300:
        positive_indicators.append("✓ Substantial article with detailed content")
    
    # 8. Date/Time Information
    has_date = bool(re.search(r'\b(january|february|march|april|may|june|july|august|september|october|november|december|\d{1,2}/\d{1,2}/\d{2,4})\b', text.lower()))
    if has_date:
        positive_indicators.append("✓ Contains date/time information")
    else:
        credibility_score -= 5
        warnings.append("⚠ No clear publication date found")
    
    # 9. Grammar and Spelling Check (basic)
    spelling_errors = detect_common_errors(text)
    if spelling_errors > 3:
        credibility_score -= 12
        warnings.append(f"⚠ Multiple spelling/grammar issues detected ({spelling_errors})")
    elif spelling_errors == 0:
        positive_indicators.append("✓ No obvious spelling errors")
    
    # Ensure score stays in valid range
    credibility_score = max(0, min(100, credibility_score))
    
    # Generate rating
    if credibility_score >= 80:
        rating = "HIGHLY CREDIBLE"
        color = "green"
        recommendation = "This article shows strong indicators of credibility. However, always cross-reference important claims."
    elif credibility_score >= 60:
        rating = "MODERATELY CREDIBLE"
        color = "yellow"
        recommendation = "This article has some credibility concerns. Verify claims with additional sources before sharing."
    elif credibility_score >= 40:
        rating = "QUESTIONABLE"
        color = "orange"
        recommendation = "This article shows multiple red flags. Be very skeptical and fact-check all claims."
    else:
        rating = "LIKELY UNRELIABLE"
        color = "red"
        recommendation = "This article shows strong indicators of misinformation. Do not share without thorough verification."
    
    # Generate summary
    summary = generate_summary(text)
    
    return {
        'credibility_score': credibility_score,
        'rating': rating,
        'color': color,
        'warnings': warnings,
        'positive_indicators': positive_indicators,
        'recommendation': recommendation,
        'summary': summary,
        'word_count': word_count,
        'analysis_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }

def extract_domain(url):
    """Extract domain from URL"""
    try:
        parsed = urlparse(url)
        domain = parsed.netloc.lower()
        # Remove www.
        domain = domain.replace('www.', '')
        return domain
    except:
        return ''

def detect_common_errors(text):
    """Basic spelling error detection"""
    common_errors = [
        r'\btheir\s+are\b', r'\btheir\s+is\b', r'\byour\s+are\b',
        r'\bits\s+a\b.*\bits\s+a\b', r'\bshould\s+of\b', r'\bcould\s+of\b',
        r'\bwould\s+of\b', r'\balot\b', r'\bnoone\b'
    ]
    
    error_count = 0
    for pattern in common_errors:
        error_count += len(re.findall(pattern, text, re.IGNORECASE))
    
    return error_count

def generate_summary(text):
    """Generate a concise summary (first 200 words or 3 sentences)"""
    sentences = re.split(r'[.!?]+', text)
    summary_sentences = [s.strip() for s in sentences[:3] if s.strip()]
    summary = '. '.join(summary_sentences)
    
    if len(summary) > 300:
        summary = summary[:300] + '...'
    
    return summary if summary else "Unable to generate summary."

@app.route('/tips')
def get_tips():
    """Educational tips for students"""
    tips = [
        "Check the source: Is it a well-known, reputable news organization?",
        "Read beyond the headline: Headlines can be misleading or sensationalized",
        "Check the date: Old stories can resurface and be presented as current news",
        "Look for citations: Credible articles cite their sources and data",
        "Cross-reference: Check if other reputable sources are reporting the same story",
        "Check the author: Research the author's credentials and expertise",
        "Be wary of bias: Consider the political or commercial motivations",
        "Check your emotions: Fake news often triggers strong emotional responses",
        "Fact-check websites: Use FactCheck.org, Snopes.com, or PolitiFact.com",
        "Look at the URL: Fake sites often mimic real news site URLs with slight changes"
    ]
    
    return jsonify({'tips': tips})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
