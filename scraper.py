from bs4 import BeautifulSoup
import requests
import time
from urllib.parse import urljoin


# Standard headers to fetch a website
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
}


def fetch_website_contents(url, char_limit=5000):
    """
    Return the title and contents of the website at the given url.
    """
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content, "html.parser")
    title = soup.title.string if soup.title else "No title found"
    if soup.body:
        for irrelevant in soup.body(["script", "style", "img", "input"]):
            irrelevant.decompose()
        text = soup.body.get_text(separator="\n", strip=True)
    else:
        text = ""
    return (title + "\n\n" + text)[:char_limit]


def fetch_website_links(url):
    """
    Return the links on the website at the given url.
    """
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content, "html.parser")
    links = [link.get("href") for link in soup.find_all("a")]
    return [link for link in links if link]


def find_abc_license_links(search_results_url):
    """
    Find all individual license links from an ABC search results page.
    Returns a list of full URLs to individual license pages.
    """
    response = requests.get(search_results_url, headers=headers)
    soup = BeautifulSoup(response.content, "html.parser")
    
    license_links = []
    
    # Look for links that contain 'single-license' in the href
    for link in soup.find_all("a", href=True):
        href = link.get("href")
        if href and "single-license" in href:
            full_url = urljoin("https://www.abc.ca.gov", href)
            if full_url not in license_links:
                license_links.append(full_url)
    
    # Also look for links with LICENSE parameter
    for link in soup.find_all("a", href=True):
        href = link.get("href")
        if href and "LICENSE=" in href:
            full_url = urljoin("https://www.abc.ca.gov", href)
            if full_url not in license_links:
                license_links.append(full_url)
    
    return license_links


def scrape_multiple_licenses(license_urls, delay=1):
    """
    Scrape multiple license pages and return their contents.
    
    Args:
        license_urls: List of URLs to scrape
        delay: Seconds to wait between requests (be polite to the server)
    
    Returns:
        List of dicts with 'url' and 'content' keys
    """
    results = []
    
    for i, url in enumerate(license_urls):
        print(f"Scraping {i+1}/{len(license_urls)}: {url}")
        try:
            content = fetch_website_contents(url, char_limit=10000)
            results.append({
                "url": url,
                "content": content,
                "success": True
            })
        except Exception as e:
            print(f"  Error: {e}")
            results.append({
                "url": url,
                "content": str(e),
                "success": False
            })
        
        # Be polite - wait between requests
        if i < len(license_urls) - 1:
            time.sleep(delay)
    
    return results


def scrape_abc_search_results(search_url, max_listings=10):
    """
    Main function: Given an ABC search results URL, find all license links
    and scrape each one.
    
    Args:
        search_url: The ABC search results page URL
        max_listings: Maximum number of listings to scrape (default 10)
    
    Returns:
        List of scraped license data
    """
    print(f"Finding license links from: {search_url}")
    license_links = find_abc_license_links(search_url)
    
    if not license_links:
        print("No license links found. The page might use JavaScript rendering.")
        print("Try using the Selenium version instead.")
        return []
    
    print(f"Found {len(license_links)} license links")
    
    # Limit to max_listings
    license_links = license_links[:max_listings]
    
    # Scrape each license page
    results = scrape_multiple_licenses(license_links)
    
    return results


def combine_results_for_llm(results, max_chars=15000):
    """
    Combine multiple scraped results into a single string for LLM processing.
    """
    combined = []
    total_chars = 0
    
    for i, result in enumerate(results):
        if result["success"]:
            entry = f"\n\n=== LICENSE {i+1} ===\nURL: {result['url']}\n\n{result['content']}"
            if total_chars + len(entry) > max_chars:
                break
            combined.append(entry)
            total_chars += len(entry)
    
    return "".join(combined)
