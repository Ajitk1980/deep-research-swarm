from tools import search_web
import sys

def main():
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
    else:
        query = "Agentic AI coding"
    
    print("Starting deep-research-swarm...")
    results = search_web(query)
    
    print(f"\nFound {len(results)} results for '{query}':\n")
    for i, res in enumerate(results, 1):
        print(f"{i}. {res.get('title', 'No Title')}")
        print(f"   {res.get('href', 'No URL')}")
        print(f"   {res.get('body', 'No Body')[:200]}...") # Truncate body
        print("-" * 40)

if __name__ == "__main__":
    main()
