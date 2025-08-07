from google.adk.tools.function_tool import FunctionTool
import requests
from bs4 import BeautifulSoup
import re
import json
from typing import Dict, List, Any

def extract_seo_content(html_content: str) -> str:
    """Extract only SEO-relevant content from HTML to reduce token usage"""
    try:
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # Remove unnecessary elements
        for element in soup(["script", "style", "link"]):
            element.decompose()
        
        # Extract only important SEO elements
        seo_content = []
        
        # Head section (title, meta tags)
        head = soup.find('head')
        if head:
            seo_content.append(str(head))
        
        # Main content area
        main = soup.find('main') or soup.find('body')
        if main:
            # Get only the first part of the body content
            body_text = main.get_text(separator=' ', strip=True)
            # Limit body text to first 2000 characters
            if len(body_text) > 2000:
                body_text = body_text[:2000] + "..."
            seo_content.append(f"<body>{body_text}</body>")
        
        # Add important structural elements
        for tag in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
            elements = soup.find_all(tag)
            if elements:
                seo_content.append(f"<{tag}_elements>")
                for elem in elements[:5]:  # Limit to first 5 of each type
                    seo_content.append(f"<{tag}>{elem.get_text(strip=True)}</{tag}>")
                seo_content.append(f"</{tag}_elements>")
        
        # Add image information
        images = soup.find_all('img')[:10]  # Limit to first 10 images
        if images:
            seo_content.append("<images>")
            for img in images:
                src = img.get('src', '')
                alt = img.get('alt', '')
                seo_content.append(f"<img src='{src}' alt='{alt}'/>")
            seo_content.append("</images>")
        
        # Add link information
        links = soup.find_all('a', href=True)[:20]  # Limit to first 20 links
        if links:
            seo_content.append("<links>")
            for link in links:
                href = link.get('href', '')
                text = link.get_text(strip=True)
                seo_content.append(f"<a href='{href}'>{text}</a>")
            seo_content.append("</links>")
        
        return "\n".join(seo_content)
    except Exception as e:
        return f"Error extracting SEO content: {str(e)}"

def fetch_website(url: str) -> str:
    """Fetch HTML content from a website URL"""
    try:
        headers = {
            'User-Agent': 'SEO-Expert-Agent/1.0 (Educational Project)'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        # Get the HTML content
        html_content = response.text
        
        # Extract only SEO-relevant content to reduce token usage
        seo_content = extract_seo_content(html_content)
        
        # Estimate token count (roughly 1 token = 4 characters for HTML)
        estimated_tokens = len(seo_content) // 4
        
        # If content is still too large, truncate it
        max_tokens = 15000  # Conservative limit
        if estimated_tokens > max_tokens:
            # Truncate to approximately max_tokens
            max_chars = max_tokens * 4
            seo_content = seo_content[:max_chars]
            
            # Try to end at a reasonable point (not in the middle of a tag)
            last_gt = seo_content.rfind('>')
            if last_gt > max_chars * 0.9:  # If we can find a closing tag near the end
                seo_content = seo_content[:last_gt + 1]
            
            # Add a note about truncation
            seo_content += f"\n<!-- Content truncated due to size limits. Original size: {len(html_content)} chars -->"
        
        return seo_content
    except Exception as e:
        return f"Error fetching website: {str(e)}"

def analyze_seo(html_content: str) -> str:
    """Analyze HTML content for SEO elements"""
    try:
        soup = BeautifulSoup(html_content, 'html.parser')
        
        analysis = {
            'title': soup.find('title').get_text().strip() if soup.find('title') else None,
            'meta_description': soup.find('meta', attrs={'name': 'description'})['content'].strip() if soup.find('meta', attrs={'name': 'description'}) else None,
            'meta_keywords': soup.find('meta', attrs={'name': 'keywords'})['content'].strip() if soup.find('meta', attrs={'name': 'keywords'}) else None,
            'h1_tags': [h1.get_text().strip() for h1 in soup.find_all('h1')],
            'h2_tags': [h2.get_text().strip() for h2 in soup.find_all('h2')],
            'h3_tags': [h3.get_text().strip() for h3 in soup.find_all('h3')],
            'images_without_alt': len([img for img in soup.find_all('img') if not img.get('alt')]),
            'total_images': len(soup.find_all('img')),
            'internal_links': len(soup.find_all('a', href=re.compile(r'^[^http]'))),
            'external_links': len(soup.find_all('a', href=re.compile(r'^https?://'))),
            'canonical_url': soup.find('link', attrs={'rel': 'canonical'})['href'] if soup.find('link', attrs={'rel': 'canonical'}) else None,
            'robots_meta': soup.find('meta', attrs={'name': 'robots'})['content'] if soup.find('meta', attrs={'name': 'robots'}) else None,
            'viewport_meta': soup.find('meta', attrs={'name': 'viewport'}) is not None,
            'charset_meta': soup.find('meta', attrs={'charset': True}) is not None,
            'open_graph_tags': {
                'og:title': soup.find('meta', attrs={'property': 'og:title'})['content'] if soup.find('meta', attrs={'property': 'og:title'}) else None,
                'og:description': soup.find('meta', attrs={'property': 'og:description'})['content'] if soup.find('meta', attrs={'property': 'og:description'}) else None,
                'og:image': soup.find('meta', attrs={'property': 'og:image'})['content'] if soup.find('meta', attrs={'property': 'og:image'}) else None,
                'og:url': soup.find('meta', attrs={'property': 'og:url'})['content'] if soup.find('meta', attrs={'property': 'og:url'}) else None,
            },
            'twitter_cards': {
                'twitter:card': soup.find('meta', attrs={'name': 'twitter:card'})['content'] if soup.find('meta', attrs={'name': 'twitter:card'}) else None,
                'twitter:title': soup.find('meta', attrs={'name': 'twitter:title'})['content'] if soup.find('meta', attrs={'name': 'twitter:title'}) else None,
                'twitter:description': soup.find('meta', attrs={'name': 'twitter:description'})['content'] if soup.find('meta', attrs={'name': 'twitter:description'}) else None,
            }
        }
        
        return json.dumps(analysis, indent=2)
    except Exception as e:
        return f"Error analyzing SEO: {str(e)}"

def score_seo(analysis_result: str) -> str:
    """Score SEO analysis on a scale of 0-100"""
    try:
        analysis = json.loads(analysis_result)
        score = 0
        max_score = 100
        breakdown = {}
        
        # Title (15 points)
        if analysis.get('title'):
            title_length = len(analysis['title'])
            if 30 <= title_length <= 60:
                score += 15
                breakdown['title'] = f"15/15 - Perfect length ({title_length} chars)"
            elif 20 <= title_length <= 70:
                score += 10
                breakdown['title'] = f"10/15 - Good length ({title_length} chars)"
            else:
                breakdown['title'] = f"0/15 - Poor length ({title_length} chars)"
        else:
            breakdown['title'] = "0/15 - Missing title"
        
        # Meta description (15 points)
        if analysis.get('meta_description'):
            desc_length = len(analysis['meta_description'])
            if 120 <= desc_length <= 160:
                score += 15
                breakdown['meta_description'] = f"15/15 - Perfect length ({desc_length} chars)"
            elif 100 <= desc_length <= 180:
                score += 10
                breakdown['meta_description'] = f"10/15 - Good length ({desc_length} chars)"
            else:
                breakdown['meta_description'] = f"0/15 - Poor length ({desc_length} chars)"
        else:
            breakdown['meta_description'] = "0/15 - Missing meta description"
        
        # H1 tags (10 points)
        h1_count = len(analysis.get('h1_tags', []))
        if h1_count == 1:
            score += 10
            breakdown['h1_tags'] = "10/10 - Perfect (1 H1 tag)"
        elif h1_count > 1:
            score += 5
            breakdown['h1_tags'] = f"5/10 - Multiple H1 tags ({h1_count})"
        else:
            breakdown['h1_tags'] = "0/10 - No H1 tags"
        
        # Images with alt text (10 points)
        total_images = analysis.get('total_images', 0)
        images_without_alt = analysis.get('images_without_alt', 0)
        if total_images == 0:
            score += 10
            breakdown['images'] = "10/10 - No images to optimize"
        elif images_without_alt == 0:
            score += 10
            breakdown['images'] = "10/10 - All images have alt text"
        else:
            alt_percentage = ((total_images - images_without_alt) / total_images) * 100
            score += int((alt_percentage / 100) * 10)
            breakdown['images'] = f"{int((alt_percentage / 100) * 10)}/10 - {alt_percentage:.1f}% of images have alt text"
        
        # Canonical URL (10 points)
        if analysis.get('canonical_url'):
            score += 10
            breakdown['canonical'] = "10/10 - Canonical URL present"
        else:
            breakdown['canonical'] = "0/10 - Missing canonical URL"
        
        # Open Graph tags (10 points)
        og_tags = analysis.get('open_graph_tags', {})
        og_score = 0
        for tag, value in og_tags.items():
            if value:
                og_score += 2.5
        score += og_score
        breakdown['open_graph'] = f"{og_score}/10 - {og_score/2.5:.0f}/4 OG tags present"
        
        # Twitter Cards (5 points)
        twitter_tags = analysis.get('twitter_cards', {})
        twitter_score = 0
        for tag, value in twitter_tags.items():
            if value:
                twitter_score += 1.25
        score += twitter_score
        breakdown['twitter_cards'] = f"{twitter_score}/5 - {twitter_score/1.25:.0f}/4 Twitter tags present"
        
        # Meta viewport (5 points)
        if analysis.get('viewport_meta'):
            score += 5
            breakdown['viewport'] = "5/5 - Viewport meta tag present"
        else:
            breakdown['viewport'] = "0/5 - Missing viewport meta tag"
        
        # Charset meta (5 points)
        if analysis.get('charset_meta'):
            score += 5
            breakdown['charset'] = "5/5 - Charset meta tag present"
        else:
            breakdown['charset'] = "0/5 - Missing charset meta tag"
        
        # Internal/External links (5 points)
        internal_links = analysis.get('internal_links', 0)
        external_links = analysis.get('external_links', 0)
        total_links = internal_links + external_links
        if total_links >= 5:
            score += 5
            breakdown['links'] = f"5/5 - Good link structure ({internal_links} internal, {external_links} external)"
        elif total_links >= 2:
            score += 3
            breakdown['links'] = f"3/5 - Moderate link structure ({internal_links} internal, {external_links} external)"
        else:
            breakdown['links'] = f"0/5 - Poor link structure ({internal_links} internal, {external_links} external)"
        
        result = {
            'total_score': score,
            'max_score': max_score,
            'percentage': (score / max_score) * 100,
            'breakdown': breakdown,
            'grade': 'A' if score >= 90 else 'B' if score >= 80 else 'C' if score >= 70 else 'D' if score >= 60 else 'F'
        }
        
        return json.dumps(result, indent=2)
    except Exception as e:
        return f"Error scoring SEO: {str(e)}"

def generate_recommendations(score_result: str) -> str:
    """Generate actionable SEO recommendations"""
    try:
        score_data = json.loads(score_result)
        breakdown = score_data.get('breakdown', {})
        recommendations = []
        
        # Title recommendations
        if 'title' in breakdown and '0/15' in breakdown['title']:
            recommendations.append("Add a compelling title tag between 30-60 characters")
        elif 'title' in breakdown and '10/15' in breakdown['title']:
            recommendations.append("Optimize your title tag to be between 30-60 characters for better click-through rates")
        
        # Meta description recommendations
        if 'meta_description' in breakdown and '0/15' in breakdown['meta_description']:
            recommendations.append("Add a meta description between 120-160 characters to improve search result snippets")
        elif 'meta_description' in breakdown and '10/15' in breakdown['meta_description']:
            recommendations.append("Optimize your meta description to be between 120-160 characters")
        
        # H1 recommendations
        if 'h1_tags' in breakdown and '0/10' in breakdown['h1_tags']:
            recommendations.append("Add a single, descriptive H1 tag to clearly indicate the page's main topic")
        elif 'h1_tags' in breakdown and '5/10' in breakdown['h1_tags']:
            recommendations.append("Use only one H1 tag per page to avoid confusing search engines")
        
        # Image recommendations
        if 'images' in breakdown and '0/10' not in breakdown['images'] and '10/10' not in breakdown['images']:
            recommendations.append("Add alt text to all images to improve accessibility and SEO")
        
        # Canonical URL recommendations
        if 'canonical' in breakdown and '0/10' in breakdown['canonical']:
            recommendations.append("Add a canonical URL to prevent duplicate content issues")
        
        # Open Graph recommendations
        if 'open_graph' in breakdown and '0/10' in breakdown['open_graph']:
            recommendations.append("Add Open Graph tags (og:title, og:description, og:image, og:url) for better social media sharing")
        elif 'open_graph' in breakdown and '5/10' in breakdown['open_graph']:
            recommendations.append("Complete your Open Graph tags for optimal social media appearance")
        
        # Twitter Cards recommendations
        if 'twitter_cards' in breakdown and '0/5' in breakdown['twitter_cards']:
            recommendations.append("Add Twitter Card meta tags for better Twitter sharing appearance")
        
        # Viewport recommendations
        if 'viewport' in breakdown and '0/5' in breakdown['viewport']:
            recommendations.append("Add a viewport meta tag for proper mobile rendering")
        
        # Charset recommendations
        if 'charset' in breakdown and '0/5' in breakdown['charset']:
            recommendations.append("Add a charset meta tag to ensure proper character encoding")
        
        # Link recommendations
        if 'links' in breakdown and '0/5' in breakdown['links']:
            recommendations.append("Add more internal and external links to improve site structure and authority")
        elif 'links' in breakdown and '3/5' in breakdown['links']:
            recommendations.append("Consider adding more relevant internal and external links")
        
        # General recommendations based on score
        percentage = score_data.get('percentage', 0)
        if percentage < 50:
            recommendations.append("Your site needs significant SEO improvements. Focus on the basics first: title, meta description, and H1 tags.")
        elif percentage < 70:
            recommendations.append("Your site has room for improvement. Focus on the missing elements identified above.")
        elif percentage < 90:
            recommendations.append("Your site is performing well. Focus on the remaining optimizations for even better results.")
        else:
            recommendations.append("Excellent SEO implementation! Consider advanced optimizations like schema markup and Core Web Vitals.")
        
        result = {
            'score_summary': f"{score_data.get('total_score', 0)}/{score_data.get('max_score', 100)} ({percentage:.1f}%) - Grade: {score_data.get('grade', 'F')}",
            'recommendations': recommendations,
            'priority_actions': recommendations[:3] if len(recommendations) >= 3 else recommendations
        }
        
        return json.dumps(result, indent=2)
    except Exception as e:
        return f"Error generating recommendations: {str(e)}"

# Create tool instances
fetch_website_tool = FunctionTool(fetch_website)
analyze_seo_tool = FunctionTool(analyze_seo)
score_seo_tool = FunctionTool(score_seo)
generate_recommendations_tool = FunctionTool(generate_recommendations)
