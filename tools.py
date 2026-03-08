from langchain.tools import tool
from ddgs import DDGS
import random

def duckduckgo_search(query: str):
    """Internal helper to perform a DuckDuckGo search using the direct library."""
    try:
        with DDGS() as ddgs:
            results = [r for r in ddgs.text(query, max_results=5)]
            if not results:
                return "No results found."
            
            formatted_results = []
            for r in results:
                title = r.get('title', 'No Title')
                body = r.get('body', 'No snippet available')
                href = r.get('href', 'No link')
                formatted_results.append(f"Title: {title}\nSnippet: {body}\nSource: {href}")
                
            return "\n\n".join(formatted_results)
    except Exception as e:
        return f"Search error: {str(e)}"

@tool
def get_destination_weather(city: str):
    """Get the REAL current weather for a specific city to help with travel planning."""
    print(f"  [TOOL] Fetching weather for: {city}")
    query = f"current weather in {city} celsius"
    try:
        result = duckduckgo_search(query)
        print(f"  [TOOL] Weather data retrieved for {city}")
        return f"Real-time Weather info for {city}:\n{result}"
    except Exception as e:
        print(f"  [TOOL ERROR] Weather fetch failed: {str(e)}")
        return f"Could not fetch live weather for {city}. Error: {str(e)}"

@tool
def get_living_costs(city: str):
    """Estimate the REAL monthly living costs for a digital nomad in a specific city using live search."""
    print(f"  [TOOL] Researching living costs in: {city}")
    query = f"monthly cost of living for digital nomad in {city} 2024 2025"
    try:
        result = duckduckgo_search(query)
        print(f"  [TOOL] Cost data retrieved for {city}")
        return f"Real-time Living Cost Data for {city}:\n{result}"
    except Exception as e:
        print(f"  [TOOL ERROR] Cost research failed: {str(e)}")
        return f"Could not fetch live cost data for {city}. Error: {str(e)}"

@tool
def search_hidden_gems(city: str):
    """Search for REAL unique, off-the-beaten-path locations and activities in a city using live search."""
    print(f"  [TOOL] Searching hidden gems in: {city}")
    query = f"hidden gems and unique off the beaten path activities in {city}"
    try:
        result = duckduckgo_search(query)
        print(f"  [TOOL] Hidden gems found for {city}")
        return f"Real-time Hidden Gems for {city}:\n{result}"
    except Exception as e:
        print(f"  [TOOL ERROR] Hidden gems search failed: {str(e)}")
        return f"Could not fetch live gems data for {city}. Error: {str(e)}"

tools = [get_destination_weather, get_living_costs, search_hidden_gems]
