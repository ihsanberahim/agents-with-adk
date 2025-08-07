# Website SEO Expert Agent – Technical Plan

## Tech Stack
- Python 3.11+
- google-adk (Agent Development Kit, for agent orchestration and tool-calling)
- requests + beautifulsoup4 (for web scraping)
- pytest (testing)

## Using LiteLLM with google-adk for OpenAI Model Support

google-adk supports using LiteLLM to call OpenAI (and other) models via an OpenAI-compatible API. This allows you to use models like GPT-4o, GPT-3.5, or others, instead of (or in addition to) Gemini.

### How to Enable LiteLLM + OpenAI

1. **Install dependencies:**
   ```bash
   pip install google-adk litellm
   ```
2. **Set your OpenAI API key:**
   ```bash
   export OPENAI_API_KEY="your-openai-key"
   ```
3. **Update your agent definition:**

```python
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from .tools import fetch_website, analyze_seo, score_seo, generate_recommendations

root_agent = Agent(
    name="seo_expert_agent",
    model=LiteLlm(model="openai/gpt-4o"),  # Use OpenAI GPT-4o via LiteLLM
    instruction="You are an SEO expert. Analyze websites for SEO optimization...",
    description="Professional SEO analysis agent with web scraping capabilities",
    tools=[
        fetch_website,
        analyze_seo,
        score_seo,
        generate_recommendations
    ]
)
```

- You can swap `"openai/gpt-4o"` for any other model supported by LiteLLM (Anthropic, Cohere, etc.).
- All your custom tools and workflow remain the same.

---

## Project Structure (Following google-adk conventions)

```
seo-expert-agent/
├── .env                          # Gemini API key / Google Cloud Project ID
├── main.py                       # FastAPI web app (optional, for web UI)
├── static/                       # Static content (if using web UI)
│   ├── js/
│   └── index.html
└── seo_agent/                    # Agent folder (following ADK naming)
    ├── __init__.py              # Python package
    ├── agent.py                 # Agent definition
    └── tools.py                 # Custom tools
```

## Implementation Details

### 1. Agent Definition (`seo_agent/agent.py`)

```python
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from .tools import fetch_website, analyze_seo, score_seo, generate_recommendations

root_agent = Agent(
    name="seo_expert_agent",
    model=LiteLlm(model="openai/gpt-4o"),  # Use OpenAI GPT-4o via LiteLLM
    instruction="""You are an SEO expert. Analyze websites for SEO optimization.\nWhen given a URL, fetch the website, analyze its SEO elements, score it, \nand provide actionable recommendations. Always be thorough and professional.""",
    description="Professional SEO analysis agent with web scraping capabilities",
    tools=[
        fetch_website,
        analyze_seo, 
        score_seo,
        generate_recommendations
    ]
)
```

### 2. Custom Tools (`seo_agent/tools.py`)

```python
from google.adk.tools import tool
import requests
from bs4 import BeautifulSoup
import re

@tool
def fetch_website(url: str) -> str:
    """Fetch HTML content from a website URL"""
    try:
        headers = {
            'User-Agent': 'SEO-Expert-Agent/1.0 (Educational Project)'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"Error fetching website: {str(e)}"

@tool  
def analyze_seo(html_content: str) -> str:
    """Analyze HTML content for SEO elements"""
    soup = BeautifulSoup(html_content, 'html.parser')
    
    analysis = {
        'title': soup.find('title').get_text() if soup.find('title') else None,
        'meta_description': soup.find('meta', attrs={'name': 'description'})['content'] if soup.find('meta', attrs={'name': 'description'}) else None,
        'h1_tags': [h1.get_text() for h1 in soup.find_all('h1')],
        'images_without_alt': len([img for img in soup.find_all('img') if not img.get('alt')]),
        'total_images': len(soup.find_all('img')),
        'internal_links': len(soup.find_all('a', href=re.compile(r'^[^http]'))),
        'external_links': len(soup.find_all('a', href=re.compile(r'^https?://'))),
    }
    
    return str(analysis)

@tool
def score_seo(analysis_result: str) -> str:
    """Score SEO analysis on a scale of 0-100"""
    # Parse analysis_result back to dict
    # Implement scoring logic based on SEO best practices
    # Return score with breakdown
    pass

@tool
def generate_recommendations(score_result: str) -> str:
    """Generate actionable SEO recommendations"""
    # Parse score_result
    # Generate specific, actionable recommendations
    pass
```

### 3. Package Initialization (`seo_agent/__init__.py`)

```python
from . import agent
```

### 4. Environment Setup (`.env`)

```
GOOGLE_API_KEY=your_gemini_api_key_here
GOOGLE_CLOUD_PROJECT_ID=your_project_id_here
OPENAI_API_KEY=your_openai_api_key_here
```

## Development Workflow

1. **Install ADK and LiteLLM:**
   ```bash
   pip install --upgrade google-adk litellm
   export SSL_CERT_FILE=$(python -m certifi)
   ```

2. **Run the agent:**
   ```bash
   adk web
   ```

3. **Access web UI:** http://localhost:8000

## Key Notes
- Always refer to the @agent-development-kit documentation during development using google-adk.
- google-adk provides agent orchestration and tool-calling, but you must implement all SEO-specific logic as custom tools.
- You can use Gemini, OpenAI, or any LiteLLM-supported model as the agent's LLM backend.
- Implement robust error handling and respect robots.txt and website terms of service.
