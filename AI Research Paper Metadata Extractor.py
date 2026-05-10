
import requests
from bs4 import BeautifulSoup
import pandas as pd
import json
import re

# CONFIG

PAPER_URL = "https://arxiv.org/abs/1706.03762"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

OUTPUT_FILE = "paper_metadata.json"

# Example keywords
MODEL_KEYWORDS = [
    "Transformer",
    "BERT",
    "GPT",
    "LLaMA",
    "ResNet"
]

DATASET_KEYWORDS = [
    "ImageNet",
    "CIFAR-10",
    "COCO",
    "WikiText",
    "Common Crawl"
]

# FETCH PAPER PAGE

def fetch_page(url):
    response = requests.get(url, headers=HEADERS)
    response.raise_for_status()
    return response.text

# EXTRACT PAPER DETAILS

def parse_paper(html):

    soup = BeautifulSoup(html, "html.parser")

    # Title
    title_tag = soup.find("h1", class_="title")
    title = title_tag.get_text(strip=True).replace("Title:", "") \
        if title_tag else "N/A"

    # Authors
    authors_tag = soup.find("div", class_="authors")

    authors = []

    if authors_tag:
        authors = [
            a.get_text(strip=True)
            for a in authors_tag.find_all("a")
        ]

    # Abstract
    abstract_tag = soup.find("blockquote", class_="abstract")

    abstract = abstract_tag.get_text(strip=True).replace("Abstract:", "") \
        if abstract_tag else "N/A"

    # Detect model mentions
    detected_models = []

    for keyword in MODEL_KEYWORDS:
        if keyword.lower() in abstract.lower():
            detected_models.append(keyword)

    # Detect dataset mentions
    detected_datasets = []

    for keyword in DATASET_KEYWORDS:
        if keyword.lower() in abstract.lower():
            detected_datasets.append(keyword)

    metadata = {
        "title": title,
        "authors": authors,
        "abstract": abstract,
        "models_detected": detected_models,
        "datasets_detected": detected_datasets
    }

    return metadata

# SAVE OUTPUT

def save_json(data, filename):

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    print(f"Saved metadata to {filename}")

# MAIN

def main():

    print("Fetching paper...")

    html = fetch_page(PAPER_URL)

    print("Extracting metadata...")

    metadata = parse_paper(html)

    save_json(metadata, OUTPUT_FILE)

    print("\nExtracted Information")
    print("-" * 40)

    for key, value in metadata.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    main()