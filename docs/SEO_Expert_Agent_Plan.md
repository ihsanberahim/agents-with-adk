# Website SEO Expert Agent Step-by-Step Plan

## 1. Define the Agent’s Purpose and Capabilities
- **Goal:** Analyze a website’s SEO by URL, score it, and provide recommendations.
- **Capabilities:**
  - Accept a URL as input
  - Fetch the website’s HTML
  - Parse and analyze SEO-relevant elements
  - Score the site on key SEO metrics
  - Generate actionable recommendations

## 2. Check ADK Tooling and Environment
- **Does the ADK support:**
  - HTTP requests (fetching web pages)?
  - HTML parsing?
  - Tool/plugin system for modular actions?
- **If not,** can you add Python packages (e.g., `requests`, `BeautifulSoup`)?

## 3. Design the Agent’s Tool-Calling Workflow
- **Tool 1:** HTTP Fetcher (gets HTML from URL)
- **Tool 2:** HTML Parser/Analyzer (extracts SEO elements)
- **Tool 3:** Scorer (calculates SEO score)
- **Tool 4:** Recommendation Generator (suggests improvements)

## 4. Implement or Configure Tools
- **HTTP Fetcher:**
  - Use built-in ADK tool or Python’s `requests` to fetch HTML.
- **HTML Parser:**
  - Use built-in tool or `BeautifulSoup` to parse HTML and extract:
    - `<title>`, `<meta>` tags, `<h1>`, `<img alt>`, etc.
- **Scorer:**
  - Write logic to assign points for good SEO practices (e.g., title present, meta description, alt text, etc.).
- **Recommendation Generator:**
  - For each missing/weak element, generate a specific recommendation.

## 5. Wire Up the Agent Logic
- Accept URL input.
- Call HTTP Fetcher tool.
- Pass HTML to HTML Parser tool.
- Pass parsed data to Scorer and Recommendation Generator.
- Return a structured report (score + recommendations).

## 6. Test with Example URLs
- Try with a few real websites.
- Validate that the agent can fetch, parse, score, and recommend.

## 7. Polish and Document
- Add error handling (invalid URLs, fetch failures, etc.).
- Document how to use the agent and what it checks for.

---

### Example Tool-Calling Flow

1. **User:** “Analyze https://example.com”
2. **Agent:**
   - Calls HTTP Fetcher → gets HTML
   - Calls HTML Parser → extracts SEO elements
   - Calls Scorer → computes score
   - Calls Recommendation Generator → creates suggestions
   - Returns:
     ```
     SEO Score: 75/100
     Recommendations:
     - Add meta description
     - Use alt text for images
     - ...etc.
     ```
