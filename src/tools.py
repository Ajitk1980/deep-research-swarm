import requests
from bs4 import BeautifulSoup
from ddgs import DDGS

def search_web(query: str, max_results: int = 5):
    """
    Search the web using DuckDuckGo.

    Args:
        query (str): The search query.
        max_results (int): Maximum number of results to return.

    Returns:
        list: A list of search results.
    """
    print(f"Searching for: {query}")
    results = []
    try:
        with DDGS() as ddgs:
            # text() returns an iterator, so we fetch max_results
            for r in ddgs.text(query, max_results=max_results):
                results.append(r)
    except Exception as e:
        print(f"Error during search: {e}")
    
    return results

def visit_page(url: str):
    """
    Visit a webpage and extract the main readable text.
    
    Args:
        url (str): The URL to visit.
        
    Returns:
        str: The extracted text or error message.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    try:
        print(f"Fetching URL: {url}")
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style", "nav", "footer"]):
            script.decompose()
            
        text = soup.get_text()
        
        # Break into lines and remove leading/trailing space on each
        lines = (line.strip() for line in text.splitlines())
        # Break multi-headlines into a line each
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        # Drop blank lines
        text = '\n'.join(chunk for chunk in chunks if chunk)
        
        return text
    except Exception as e:
        return f"Error visiting page: {e}"

if __name__ == "__main__":
    # Test the function directly
    print("Testing search_web...")
    res = search_web("python duckduckgo-search", max_results=1)
    if res:
        print(f"Search result: {res[0]}")
        first_url = res[0].get('href')
        if first_url:
            print(f"Visiting: {first_url}")
            content = visit_page(first_url)
            print("-" * 40)
            print(f"Content preview:\n{content[:500]}")
            print("-" * 40)
        else:
            print("No URL found in the first result.")
    else:
        print("No search results found.")
