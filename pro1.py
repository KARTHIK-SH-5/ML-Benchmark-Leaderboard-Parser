

import requests
from bs4 import BeautifulSoup
import pandas as pd
import json
import time

# CONFIGURATION

URL = "https://huggingface.co/papers/2412.20138"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

OUTPUT_CSV = "leaderboard_data.csv"
OUTPUT_JSON = "leaderboard_data.json"

# FUNCTION: Fetch webpage

def fetch_page(url):
    """
    Fetch HTML content from a webpage.
    """

    print(f"Fetching data from: {url}")

    response = requests.get(url, headers=HEADERS)

    # Raise exception if request fails
    response.raise_for_status()

    return response.text

# FUNCTION: Parse leaderboard data

def parse_leaderboards(html):
    """
    Parse benchmark leaderboard information.

    Extracts:
    - Task name
    - Model name
    - Dataset name
    - Score
    """

    soup = BeautifulSoup(html, "html.parser")

    leaderboard_data = []

    # Find leaderboard cards
    cards = soup.find_all("div", class_="card")

    for card in cards:

        try:
            # Extract task name
            task_tag = card.find("h1")
            task_name = task_tag.text.strip() if task_tag else "N/A"

            # Extract model information
            model_tag = card.find("td", class_="model-name")
            model_name = model_tag.text.strip() if model_tag else "N/A"

            # Extract dataset information
            dataset_tag = card.find("span", class_="dataset-name")
            dataset_name = dataset_tag.text.strip() if dataset_tag else "N/A"

            # Extract benchmark score
            score_tag = card.find("td", class_="score")
            score = score_tag.text.strip() if score_tag else "N/A"

            leaderboard_data.append({
                "task": task_name,
                "model": model_name,
                "dataset": dataset_name,
                "score": score
            })

        except Exception as e:
            print("Error parsing card:", e)

    return leaderboard_data


# FUNCTION: Save CSV


def save_csv(data, filename):
    """
    Save extracted data to CSV.
    """

    df = pd.DataFrame(data)

    df.to_csv(filename, index=False)

    print(f"CSV saved: {filename}")


# FUNCTION: Save JSON


def save_json(data, filename):
    """
    Save extracted data to JSON.
    """

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    print(f"JSON saved: {filename}")

# MAIN EXECUTION


def main():

    start_time = time.time()

    # Step 1: Fetch webpage
    html = fetch_page(URL)

    # Step 2: Parse benchmark information
    leaderboard_data = parse_leaderboards(html)

    # Step 3: Save outputs
    save_csv(leaderboard_data, OUTPUT_CSV)
    save_json(leaderboard_data, OUTPUT_JSON)

    # Step 4: Display summary
    print("\nExtraction Summary")
    print("-" * 40)
    print(f"Total records extracted: {len(leaderboard_data)}")

    elapsed = round(time.time() - start_time, 2)

    print(f"Execution time: {elapsed} seconds")

    # Preview first few entries
    print("\nSample Records:")
    for row in leaderboard_data[:5]:
        print(row)

# ENTRY POINT

if __name__ == "__main__":
    main()