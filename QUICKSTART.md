# Fake News Detector - Quick Start Guide

## 🚀 Getting Started in 3 Steps

### 1️⃣ Install Dependencies
Open your terminal in this folder and run:
```bash
pip install -r requirements.txt
```

### 2️⃣ Start the Application
```bash
python app.py
```

### 3️⃣ Open in Browser
Navigate to: **http://localhost:5000**

## 🎯 Try It Out

**Example Article to Test:**
```
Scientists at the University of Cambridge have discovered a new method for detecting early signs of Alzheimer's disease using AI-powered brain scans. 

According to Dr. Sarah Johnson, lead researcher on the project, "This breakthrough could allow us to identify Alzheimer's up to 10 years before symptoms appear."

The research, published in the journal Nature Medicine on January 15, 2026, involved analyzing brain scans from over 5,000 patients using machine learning algorithms.
```

**Or Try a Fake News Example:**
```
SHOCKING! Doctors HATE this ONE WEIRD TRICK that melts belly fat overnight! 

You won't believe what they're hiding from you! This miracle cure will change your life FOREVER! 

Click here NOW before Big Pharma shuts us down! They don't want you to know this secret!
```

## 📊 What to Expect

- **Green (80-100)**: Highly credible news
- **Yellow (60-79)**: Moderately credible
- **Orange (40-59)**: Questionable content
- **Red (0-39)**: Likely fake news

## ⚡ Quick Tips

- Press **Ctrl+Enter** to analyze quickly
- Switch between text and URL tabs
- Scroll down to see educational tips
- Check both concerns and positive indicators

## 🛠️ Troubleshooting

**Port already in use?**
Edit `app.py` and change the port:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

**Missing modules?**
Make sure you're in the correct folder and run:
```bash
pip install Flask Flask-CORS requests
```

## 🎓 For Educators

Use this tool to:
- Teach media literacy
- Demonstrate credibility indicators
- Show students how to verify sources
- Practice critical thinking skills

---

**Have questions?** Check the full README.md for detailed documentation.
