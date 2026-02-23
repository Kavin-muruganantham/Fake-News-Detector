import streamlit as st
import re
from datetime import datetime
from urllib.parse import urlparse

# Credible sources
CREDIBLE_SOURCES = {
    'bbc.com', 'reuters.com', 'apnews.com', 'npr.org', 'pbs.org',
    'nytimes.com', 'washingtonpost.com', 'theguardian.com', 'wsj.com',
    'cnn.com', 'abcnews.go.com', 'cbsnews.com', 'nbcnews.com'
}

FAKE_NEWS_INDICATORS = [
    'you won\'t believe', 'shocking', 'doctors hate', 'this one trick',
    'click here', 'must read', 'breaking:', 'urgent:', 'miracle cure'
]

EMOTIONAL_WORDS = [
    'outrageous', 'devastating', 'terrifying', 'incredible', 'unbelievable'
]


def extract_domain(url):
    try:
        parsed = urlparse(url)
        return parsed.netloc.replace('www.', '')
    except:
        return ''


def generate_summary(text):
    sentences = re.split(r'[.!?]+', text)
    return '. '.join(sentences[:3])


def perform_analysis(text, url):
    score = 100
    warnings = []
    positives = []

    if url:
        domain = extract_domain(url)
        if domain in CREDIBLE_SOURCES:
            positives.append("Trusted source")
        else:
            score -= 15
            warnings.append("Unknown news source")

    clickbait = sum(1 for x in FAKE_NEWS_INDICATORS if x in text.lower())
    if clickbait:
        score -= clickbait * 10
        warnings.append("Clickbait language detected")

    emotional = sum(1 for x in EMOTIONAL_WORDS if x in text.lower())
    if emotional > 2:
        score -= 15
        warnings.append("Too emotional language")

    score = max(0, min(100, score))

    if score >= 70:
        rating = "REAL NEWS"
    elif score >= 40:
        rating = "SUSPICIOUS"
    else:
        rating = "FAKE NEWS"

    return score, rating, warnings, positives, generate_summary(text)


# ---------- STREAMLIT UI ----------

st.title("📰 Fake News Detector for Students")

text = st.text_area("Paste News Article Text")
url = st.text_input("Optional: Enter News URL")

if st.button("Analyze News"):
    if text.strip() == "":
        st.warning("Please enter news text")
    else:
        score, rating, warn, pos, summary = perform_analysis(text, url)

        st.subheader("Result")
        st.metric("Credibility Score", f"{score}%")
        st.write("### Rating:", rating)

        st.write("### Summary")
        st.write(summary)

        st.write("### Warnings")
        for w in warn:
            st.write("⚠", w)

        st.write("### Positive Indicators")
        for p in pos:
            st.write("✅", p)

        st.caption("Analysis Time: " + datetime.now().strftime("%Y-%m-%d %H:%M"))