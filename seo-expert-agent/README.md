# SEO Expert Agent

A professional SEO analysis agent built with Google's Agent Development Kit (ADK) that analyzes websites for SEO optimization and provides actionable recommendations.

## Features

- **Comprehensive SEO Analysis**: Analyzes title tags, meta descriptions, headings, images, links, and more
- **Scoring System**: Provides a 0-100 SEO score with detailed breakdown
- **Actionable Recommendations**: Generates specific, prioritized recommendations for improvement
- **Social Media Optimization**: Checks Open Graph and Twitter Card tags
- **Mobile Optimization**: Validates viewport and responsive design elements
- **Web Interface**: Easy-to-use web UI for analyzing websites

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Environment Variables

Create a `.env` file in the project root:

```bash
GOOGLE_API_KEY=your_gemini_api_key_here
GOOGLE_CLOUD_PROJECT_ID=your_project_id_here
OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Run the Agent

```bash
cd seo-expert-agent
adk web
```

### 4. Access the Web Interface

Open your browser and go to: http://localhost:8000

## Usage

### Web Interface

1. Enter a website URL in the input field
2. Click "Analyze" to start the SEO analysis
3. View the comprehensive report including:
   - Overall SEO score and grade
   - Detailed breakdown of each SEO element
   - Specific recommendations for improvement
   - Priority actions to take

### Command Line

You can also interact with the agent directly via command line:

```bash
adk chat
```

Then ask: "Analyze the SEO of https://example.com"

## SEO Elements Analyzed

The agent checks for the following SEO elements:

### Basic SEO (40 points)
- **Title Tag** (15 points): Length, relevance, and optimization
- **Meta Description** (15 points): Length and content quality
- **H1 Tags** (10 points): Presence and proper usage

### Technical SEO (25 points)
- **Canonical URLs** (10 points): Duplicate content prevention
- **Meta Viewport** (5 points): Mobile responsiveness
- **Charset Meta** (5 points): Character encoding
- **Image Alt Text** (10 points): Accessibility and SEO

### Social Media (15 points)
- **Open Graph Tags** (10 points): Facebook/LinkedIn sharing
- **Twitter Cards** (5 points): Twitter sharing optimization

### Link Structure (5 points)
- **Internal/External Links** (5 points): Site structure and authority

### Advanced Features (15 points)
- **Robots Meta** (5 points): Search engine directives
- **Meta Keywords** (5 points): Legacy but still checked
- **Link Quality** (5 points): Overall link structure

## Scoring System

- **A (90-100)**: Excellent SEO implementation
- **B (80-89)**: Good SEO with room for improvement
- **C (70-79)**: Average SEO performance
- **D (60-69)**: Below average, needs significant work
- **F (0-59)**: Poor SEO, requires immediate attention

## Configuration

### Using Different Models

The agent is configured to use OpenAI's GPT-4o via LiteLLM. You can change the model in `seo_agent/agent.py`:

```python
# For OpenAI GPT-4o (current)
model=LiteLlm(model="openai/gpt-4o")

# For OpenAI GPT-3.5-turbo
model=LiteLlm(model="openai/gpt-3.5-turbo")

# For Anthropic Claude
model=LiteLlm(model="anthropic/claude-3-sonnet")

# For Google Gemini (if available)
from google.adk.models.gemini import Gemini
model=Gemini(model="gemini-1.5-pro")
```

### Customizing SEO Scoring

You can modify the scoring logic in `seo_agent/tools.py` in the `score_seo` function to adjust point values or add new SEO elements.

## Error Handling

The agent includes robust error handling for:
- Invalid URLs
- Network timeouts
- Malformed HTML
- Missing API keys
- Rate limiting

## Best Practices

1. **Respect robots.txt**: The agent uses a proper User-Agent and respects website terms
2. **Rate Limiting**: Built-in delays to avoid overwhelming servers
3. **Error Recovery**: Graceful handling of network issues and malformed content
4. **Professional Analysis**: Focuses on actionable, specific recommendations

## Development

### Project Structure

```
seo-expert-agent/
├── seo_agent/
│   ├── __init__.py
│   ├── agent.py          # Main agent definition
│   └── tools.py          # Custom SEO analysis tools
├── requirements.txt       # Python dependencies
├── README.md            # This file
└── .env                 # Environment variables (create this)
```

### Adding New SEO Elements

To add new SEO elements to analyze:

1. Add the extraction logic in `analyze_seo()` function
2. Add scoring logic in `score_seo()` function
3. Add recommendations in `generate_recommendations()` function

### Testing

The agent includes comprehensive error handling and can be tested with various types of websites. For testing, try:

- Well-optimized sites (should score 80+)
- Basic sites (should score 40-70)
- Poorly optimized sites (should score 0-40)

## License

This project is for educational purposes. Please respect website terms of service and robots.txt when using this tool.

## Contributing

Feel free to submit issues and enhancement requests!
