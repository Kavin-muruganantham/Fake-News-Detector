# 🛡️ Fake News Detector for Students

An AI-powered web application that helps students identify potentially fake news and misinformation by analyzing articles for credibility indicators.

## 🎯 Features

### **Comprehensive Analysis**
- **Source Domain Verification**: Checks against a database of credible news sources
- **Clickbait Detection**: Identifies sensationalist phrases and clickbait patterns
- **Emotional Language Analysis**: Detects manipulation through excessive emotional words
- **Citation Checking**: Verifies presence of quotes and source attributions
- **Grammar & Spelling Assessment**: Identifies poor writing quality
- **Content Depth Evaluation**: Analyzes article length and substance
- **Date Verification**: Checks for temporal information

### **User-Friendly Interface**
- Clean, modern design optimized for students
- Dual input modes: Paste text or enter URL
- Real-time credibility scoring (0-100)
- Color-coded ratings (Highly Credible, Moderately Credible, Questionable, Likely Unreliable)
- Detailed breakdown of concerns and positive indicators
- Article summary generation
- Educational tips for media literacy

### **Educational Component**
- 10 essential tips for identifying fake news
- "How It Works" section explaining the analysis process
- Recommendations based on credibility score
- Promotes critical thinking and verification skills

## 🚀 Installation & Setup

### **Prerequisites**
- Python 3.8 or higher
- pip (Python package manager)

### **Step 1: Install Dependencies**
```bash
pip install -r requirements.txt
```

### **Step 2: Run the Application**
```bash
python app.py
```

### **Step 3: Access the Application**
Open your web browser and navigate to:
```
http://localhost:5000
```

## 📖 How to Use

### **Method 1: Paste Article Text**
1. Click on the "Paste Text" tab
2. Copy and paste the article content into the text area
3. Click "Analyze Article"
4. View the comprehensive credibility analysis

### **Method 2: Enter Article URL**
1. Click on the "Enter URL" tab
2. Paste the article URL
3. Click "Analyze Article"
4. Note: URL mode analyzes the domain; for full analysis, paste the article text

### **Understanding the Results**

**Credibility Score (0-100)**
- **80-100**: Highly Credible - Strong indicators of reliability
- **60-79**: Moderately Credible - Some concerns but generally trustworthy
- **40-59**: Questionable - Multiple red flags, verify carefully
- **0-39**: Likely Unreliable - Strong indicators of misinformation

**Indicators**
- **Concerns**: Issues that reduce credibility (clickbait, poor grammar, etc.)
- **Positive Indicators**: Features that increase credibility (citations, credible source, etc.)

## 🧠 How It Works

The application uses multiple analysis techniques:

1. **Source Analysis**: Compares the domain against known credible sources (BBC, Reuters, AP News, NPR, etc.)

2. **Language Pattern Detection**:
   - Scans for clickbait phrases ("You won't believe", "Doctors hate this", etc.)
   - Detects excessive emotional language
   - Identifies ALL CAPS overuse
   - Counts exclamation marks

3. **Content Quality Assessment**:
   - Verifies presence of quotes and attributions
   - Checks for proper grammar and spelling
   - Evaluates article length and depth
   - Looks for date/time information

4. **Scoring Algorithm**:
   - Starts at 100 (perfect score)
   - Deducts points for red flags
   - Awards bonus points for positive indicators
   - Provides contextual recommendations

## 📁 Project Structure

```
fake-news-detector/
├── app.py                 # Flask backend with analysis logic
├── requirements.txt       # Python dependencies
├── README.md             # Documentation
├── templates/
│   └── index.html        # Main HTML template
└── static/
    ├── style.css         # Styling and animations
    └── script.js         # Frontend interactivity
```

## 🎓 Educational Tips Included

1. Check the source - Is it a reputable news organization?
2. Read beyond the headline - Headlines can be misleading
3. Check the date - Old stories can resurface
4. Look for citations - Credible articles cite sources
5. Cross-reference - Verify with multiple sources
6. Check the author - Research their credentials
7. Be wary of bias - Consider motivations
8. Check your emotions - Fake news triggers strong reactions
9. Use fact-checking websites - FactCheck.org, Snopes, PolitiFact
10. Look at the URL - Fake sites mimic real ones

## ⚙️ Technical Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with responsive design
- **Icons**: Font Awesome 6.0
- **API**: RESTful JSON endpoints

## 🔧 Customization

### **Add More Credible Sources**
Edit the `CREDIBLE_SOURCES` set in `app.py`:
```python
CREDIBLE_SOURCES = {
    'bbc.com', 'reuters.com', 'your-source.com'
}
```

### **Adjust Scoring Weights**
Modify the point deductions in the `perform_analysis()` function in `app.py`.

### **Customize Appearance**
Edit CSS variables in `static/style.css`:
```css
:root {
    --primary-color: #2563eb;
    --success-color: #10b981;
    --warning-color: #f59e0b;
    --danger-color: #ef4444;
}
```

## 🚨 Important Disclaimer

This tool provides **automated analysis** and should be used as a **guide**, not absolute truth. Students should:
- Always use critical thinking
- Verify important claims with multiple sources
- Consult fact-checking organizations for controversial topics
- Understand that no automated system is 100% accurate

## 🌟 Future Enhancements

Potential features for future versions:
- [ ] Integration with fact-checking APIs (FactCheck.org, Snopes)
- [ ] Machine learning model training on labeled fake news datasets
- [ ] Browser extension version
- [ ] Multi-language support
- [ ] User accounts to save analysis history
- [ ] Comparison mode for multiple articles
- [ ] Social media post analysis
- [ ] Image/video verification

## 📝 License

This project is created for educational purposes. Feel free to use and modify for learning and non-commercial applications.

## 🤝 Contributing

Students and educators are welcome to:
- Report bugs or issues
- Suggest new features
- Improve the credibility algorithm
- Add more educational resources
- Translate to other languages

## 📧 Support

For questions or feedback about this educational tool, please create an issue in the project repository.

---

**Made with ❤️ for students fighting misinformation**

*Remember: The best defense against fake news is education, critical thinking, and healthy skepticism!*
