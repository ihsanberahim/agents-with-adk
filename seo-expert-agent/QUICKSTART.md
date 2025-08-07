# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### 1. Run the Setup Script
```bash
cd seo-expert-agent
python setup.py
```

This will:
- Install all dependencies
- Create a `.env` file template
- Run tests to verify everything works

### 2. Configure API Keys
Edit the `.env` file with your API keys:
```bash
# For OpenAI (recommended)
OPENAI_API_KEY=your_openai_api_key_here

# For Google Gemini (alternative)
GOOGLE_API_KEY=your_gemini_api_key_here
GOOGLE_CLOUD_PROJECT_ID=your_project_id_here
```

### 3. Start the Web Interface
```bash
adk web
```

Then open: http://localhost:8000

### 4. Test with a Website
Enter a URL like `https://example.com` and click "Analyze"

## 🎯 What You'll Get

The agent will provide:
- **SEO Score**: 0-100 with letter grade (A-F)
- **Detailed Breakdown**: Points for each SEO element
- **Actionable Recommendations**: Specific improvements to make
- **Priority Actions**: Top 3 things to fix first

## 🔧 Alternative Usage

### Command Line Interface
```bash
adk chat
```
Then ask: "Analyze the SEO of https://example.com"

### Test the Tools
```bash
python test_agent.py
```

## 📊 SEO Elements Analyzed

- **Title Tags** (15 pts): Length and optimization
- **Meta Descriptions** (15 pts): Length and content
- **H1 Tags** (10 pts): Proper usage
- **Image Alt Text** (10 pts): Accessibility
- **Canonical URLs** (10 pts): Duplicate content prevention
- **Open Graph Tags** (10 pts): Social media sharing
- **Mobile Optimization** (5 pts): Viewport meta
- **Link Structure** (5 pts): Internal/external links
- **Technical SEO** (10 pts): Charset, robots meta
- **Twitter Cards** (5 pts): Twitter sharing

## 🎯 Scoring System

- **A (90-100)**: Excellent SEO
- **B (80-89)**: Good with room for improvement
- **C (70-79)**: Average performance
- **D (60-69)**: Below average
- **F (0-59)**: Needs immediate attention

## 🚨 Troubleshooting

### Common Issues

1. **"Module not found" errors**
   ```bash
   pip install -r requirements.txt
   ```

2. **API key errors**
   - Check your `.env` file has correct API keys
   - Ensure you have credits in your OpenAI/Google account

3. **Network errors**
   - Check your internet connection
   - Some websites may block automated requests

4. **ADK not found**
   ```bash
   pip install --upgrade google-adk
   ```

### Getting Help

- Check the full [README.md](README.md) for detailed documentation
- Run `python test_agent.py` to diagnose issues
- Ensure all dependencies are installed: `pip list | grep -E "(google-adk|litellm|requests|beautifulsoup4)"`

## 🎉 You're Ready!

Your SEO Expert Agent is now ready to analyze any website and provide professional SEO recommendations!
