#!/usr/bin/env python3
"""
Test script for the SEO Expert Agent
Run this to verify the agent is working correctly
"""

import json
import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_tools():
    """Test the individual tools without the agent"""
    print("Testing SEO Expert Agent Tools...")
    print("=" * 50)
    
    try:
        # Import the functions directly for testing
        from seo_agent.tools import fetch_website, analyze_seo, score_seo, generate_recommendations
        
        # Test URL
        test_url = "https://example.com"
        
        print(f"1. Testing fetch_website with {test_url}")
        html_content = fetch_website(test_url)
        if html_content.startswith("Error"):
            print(f"   ❌ Error: {html_content}")
            return False
        else:
            print("   ✅ Successfully fetched HTML content")
        
        print("\n2. Testing analyze_seo")
        analysis = analyze_seo(html_content)
        if analysis.startswith("Error"):
            print(f"   ❌ Error: {analysis}")
            return False
        else:
            print("   ✅ Successfully analyzed SEO elements")
            # Pretty print the analysis
            try:
                analysis_data = json.loads(analysis)
                print("   📊 Analysis Summary:")
                print(f"      - Title: {analysis_data.get('title', 'None')}")
                print(f"      - Meta Description: {analysis_data.get('meta_description', 'None')}")
                print(f"      - H1 Tags: {len(analysis_data.get('h1_tags', []))}")
                print(f"      - Images: {analysis_data.get('total_images', 0)} total, {analysis_data.get('images_without_alt', 0)} without alt")
            except json.JSONDecodeError:
                print("   ⚠️  Could not parse analysis JSON")
        
        print("\n3. Testing score_seo")
        score_result = score_seo(analysis)
        if score_result.startswith("Error"):
            print(f"   ❌ Error: {score_result}")
            return False
        else:
            print("   ✅ Successfully scored SEO")
            try:
                score_data = json.loads(score_result)
                print(f"   📈 Score: {score_data.get('total_score', 0)}/{score_data.get('max_score', 100)} ({score_data.get('percentage', 0):.1f}%) - Grade: {score_data.get('grade', 'F')}")
            except json.JSONDecodeError:
                print("   ⚠️  Could not parse score JSON")
        
        print("\n4. Testing generate_recommendations")
        recommendations = generate_recommendations(score_result)
        if recommendations.startswith("Error"):
            print(f"   ❌ Error: {recommendations}")
            return False
        else:
            print("   ✅ Successfully generated recommendations")
            try:
                rec_data = json.loads(recommendations)
                print(f"   📋 {len(rec_data.get('recommendations', []))} recommendations generated")
                print("   🎯 Priority Actions:")
                for action in rec_data.get('priority_actions', [])[:3]:
                    print(f"      - {action}")
            except json.JSONDecodeError:
                print("   ⚠️  Could not parse recommendations JSON")
        
        print("\n" + "=" * 50)
        print("✅ All tools are working correctly!")
        return True
        
    except ImportError as e:
        print(f"❌ Import Error: {e}")
        print("Make sure you have installed all dependencies:")
        print("pip install -r requirements.txt")
        return False
    except Exception as e:
        print(f"❌ Unexpected Error: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_agent():
    """Test the agent configuration"""
    print("\nTesting Agent Configuration...")
    print("=" * 50)
    
    try:
        from seo_agent.agent import root_agent
        
        print(f"✅ Agent Name: {root_agent.name}")
        print(f"✅ Agent Description: {root_agent.description}")
        print(f"✅ Number of Tools: {len(root_agent.tools)}")
        print(f"✅ Model Type: {type(root_agent.model).__name__}")
        
        print("\n📋 Available Tools:")
        for tool in root_agent.tools:
            print(f"   - {tool.name}: {tool.description}")
        
        print("\n" + "=" * 50)
        print("✅ Agent configuration is correct!")
        return True
        
    except Exception as e:
        print(f"❌ Agent Error: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Run all tests"""
    print("SEO Expert Agent Test Suite")
    print("=" * 50)
    
    tools_ok = test_tools()
    agent_ok = test_agent()
    
    if tools_ok and agent_ok:
        print("\n🎉 All tests passed! Your SEO Expert Agent is ready to use.")
        print("\nNext steps:")
        print("1. Set up your environment variables in .env file")
        print("2. Run 'adk web' to start the web interface")
        print("3. Or run 'adk chat' for command-line interaction")
        return 0
    else:
        print("\n❌ Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
