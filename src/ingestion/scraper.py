import requests
from bs4 import BeautifulSoup
import json
import os
import time
import random

BASE_URL = "https://community.renesas.com"
# Targeting a specific active forum for the POC, e.g., RA Family MCUs
START_URL = "https://community.renesas.com/mcu-mpu/ra/"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://www.google.com/"
}

DATA_DIR = "data/raw"
os.makedirs(DATA_DIR, exist_ok=True)

def fetch_page(url):
    try:
        time.sleep(random.uniform(1, 3)) # Polite delay
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        return response.text
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None

def parse_thread_list(html):
    soup = BeautifulSoup(html, 'html.parser')
    threads = []
    
    # Inspection required: Usually forum threads are in a list / table
    # Generic attempt to find links that look like threads
    # Renesas likely uses Telligent Community or similar
    
    # Look for common thread list items
    # This is a guess; we will refine after first run output
    for link in soup.find_all('a', href=True):
        href = link['href']
        # Heuristic: Thread URLs often contain /f/ (forum) and /t/ (thread) or just deep paths
        # For Renesas, it seems to be /mcu-mpu/ra/f/forum/number/title
        if "/f/" in href and "/t/" not in href: # Maybe logic for forum vs thread
             pass
        
        # Heuristic for Renesas based on typical URL structures seen in search
        # e.g. https://community.renesas.com/mcu-mpu/ra/f/forum/29928/ra2l1-can-fd-driver
        if "/f/" in href and len(href.split('/')) > 6:
             full_url = href if href.startswith("http") else BASE_URL + href
             title = link.get_text(strip=True)
             if len(title) > 10: # Avoid small nav links
                threads.append({"url": full_url, "title": title})
    
    # Remove duplicates
    unique_threads = {t['url']: t for t in threads}.values()
    return list(unique_threads)

def scrape_thread(url):
    html = fetch_page(url)
    if not html:
        return None
        
    soup = BeautifulSoup(html, 'html.parser')
    
    # Generic content extraction
    # Try to find the main post and replies
    
    # Hypothesis: Class names often contain 'post', 'thread', 'content'
    # For Telligent/Zimbra (common enterprise), usage is often .stand-alone-post or .content
    
    title = soup.find('h1')
    title_text = title.get_text(strip=True) if title else "No Title"
    
    # Get all text from generic containers if specific ones fail
    # This is a "catch-all" strategy for the POC
    main_content = ""
    # Try common selectors
    possible_content = soup.select('.post-content, .content-filtered, .ui-wiki-content')
    if possible_content:
        main_content = "\n".join([p.get_text(strip=True) for p in possible_content])
    else:
        # Fallback: Get all paragraphs
        paras = soup.find_all('p')
        main_content = "\n".join([p.get_text(strip=True) for p in paras if len(p.get_text(strip=True)) > 20])

    return {
        "url": url,
        "title": title_text,
        "content": main_content,
        "scraped_at": time.time()
    }

def main():
    print(f"Starting scrape of {START_URL}")
    html = fetch_page(START_URL)
    if not html:
        print("Failed to fetch start page.")
        return

    threads = parse_thread_list(html)
    print(f"Found {len(threads)} potential threads.")
    
    # Limit to 5 threads for POC speed
    results = []
    for i, thread in enumerate(threads[:5]):
        print(f"Scraping {i+1}/5: {thread['title']}")
        data = scrape_thread(thread['url'])
        if data:
            results.append(data)
            
    output_path = os.path.join(DATA_DIR, "scraped_data.json")
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2)
    
    print(f"Saved {len(results)} items to {output_path}")

if __name__ == "__main__":
    main()
