from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from .tools import fetch_website_tool, analyze_seo_tool, score_seo_tool, generate_recommendations_tool

root_agent = Agent(
    name="seo_expert_agent",
    model=LiteLlm(model="openai/gpt-4o"),  # Use OpenAI GPT-4o via LiteLLM
    instruction="""You are an SEO expert. Analyze websites for SEO optimization.

When given a URL, follow this workflow:
1. Fetch the website HTML using the fetch_website tool
2. Analyze the HTML for SEO elements using the analyze_seo tool
3. Score the SEO performance using the score_seo tool
4. Generate actionable recommendations using the generate_recommendations tool

Always be thorough and professional in your analysis. Present the results in a clear, structured format that includes:
- Overall SEO score and grade
- Detailed breakdown of each SEO element
- Specific, actionable recommendations
- Priority actions the user should take

If there are any errors during the process, explain what went wrong and suggest alternatives.""",
    description="Professional SEO analysis agent with web scraping capabilities",
    tools=[
        fetch_website_tool,
        analyze_seo_tool,
        score_seo_tool,
        generate_recommendations_tool
    ]
)
