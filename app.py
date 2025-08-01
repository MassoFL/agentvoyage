# This will be the main file for the trip planning agent.
import argparse
import requests
from bs4 import BeautifulSoup

def search_web(query):
    """
    Performs a web search and returns the text content of the results.
    """
    print(f"Searching for: {query}")
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'}
        # Using DuckDuckGo as it's generally less restrictive for scraping than Google.
        response = requests.get(f"https://html.duckduckgo.com/html/?q={query}", headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')

        results = []
        for result in soup.find_all('div', class_='result'):
            title_element = result.find('a', class_='result__a')
            snippet_element = result.find('a', class_='result__snippet')
            if title_element and snippet_element:
                results.append({
                    'title': title_element.get_text(strip=True),
                    'snippet': snippet_element.get_text(strip=True)
                })

        return results
    except requests.exceptions.RequestException as e:
        return f"An error occurred: {e}"

def plan_trip(budget, cities):
    """
    Plans a trip based on a budget and a list of cities.
    """
    print("="*40)
    print(f"Trip Plan Summary")
    print("="*40)
    print(f"Total Budget: ${budget}")
    print(f"Cities to Visit: {', '.join(cities)}")
    print("="*40)

    budget_per_city = budget / len(cities)

    for city in cities:
        print(f"\nCity: {city.upper()}")
        print(f"Budget for this city: ${budget_per_city:.2f}")
        print("-"*20)

        # Search for flights
        flight_query = f"flights to {city} under ${budget_per_city}"
        flight_results = search_web(flight_query)
        print(f"\n--- Flight Options for {city} ---")
        if isinstance(flight_results, list) and flight_results:
            for i, result in enumerate(flight_results[:3]):
                print(f"{i+1}. {result['title']}\n   - {result['snippet']}")
        else:
            print("Could not retrieve flight information.")

        # Search for accommodation
        accommodation_budget = budget_per_city / 5 # Assuming a 5-day trip
        accommodation_query = f"hotels in {city} under ${accommodation_budget:.2f}"
        accommodation_results = search_web(accommodation_query)
        print(f"\n--- Accommodation Options for {city} (approx. ${accommodation_budget:.2f}/night) ---")
        if isinstance(accommodation_results, list) and accommodation_results:
            for i, result in enumerate(accommodation_results[:3]):
                print(f"{i+1}. {result['title']}\n   - {result['snippet']}")
        else:
            print("Could not retrieve accommodation information.")

    print("\n" + "="*40)
    print("End of Trip Plan")
    print("="*40)

def main():
    """
    Main function to run the trip planning agent.
    """
    parser = argparse.ArgumentParser(description="Trip Planner Agent")
    parser.add_argument("--budget", type=float, required=True, help="Your budget for the trip.")
    parser.add_argument("--cities", nargs="+", required=True, help="A list of cities to visit.")
    args = parser.parse_args()

    plan_trip(args.budget, args.cities)

if __name__ == "__main__":
    main()
