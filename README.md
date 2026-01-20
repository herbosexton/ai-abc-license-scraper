# AI ABC License Scraper (LLM Summarizer)

Scrapes California ABC (Alcoholic Beverage Control) license data and uses AI to extract structured business information.

##  What it does
- Takes an ABC license listing or license detail URL
- Fetches the page content (handles dynamic pages when needed)
- Extracts useful business/license info
- Sends the content to an OpenAI model for a clean summary
- Prints the summary in a readable format

- **Single License Scraping**: Fetch details from individual license pages
- **Multi-Page Scraping**: Automatically find and scrape all licenses from search results
- **AI-Powered Extraction**: Uses OpenAI/GPT to extract structured data (business name, address, owners, etc.)
- **Selenium Support**: Handles JavaScript-rendered pages when basic scraping doesn't work
- **Configurable Limits**: Control how many licenses to scrape and process

## How It Works

1. Provide an ABC search results URL (e.g., new applications, renewals, by county)
2. Scraper finds all individual license links on the page
3. Each license page is scraped for content
4. Combined data is sent to an LLM for structured extraction
5. Results displayed as a formatted markdown table

## Tech Stack

- Python 3.12+
- Jupyter Notebook
- Requests + BeautifulSoup (static pages)
- Selenium + ChromeDriver (JavaScript-rendered pages)
- OpenAI API (GPT-4.1-mini/nano)
- python-dotenv

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

Or with uv:
```bash
uv pip install -r requirements.txt
```

### 2. Set up your API key

Create a `.env` file in the project root:
```
OPENAI_API_KEY=sk-proj-your-key-here
```

### 3. Run the notebook

Open `abc_license_scraper.ipynb` in Cursor/VS Code/Jupyter and run cells from top to bottom.

## Usage

### Basic: Scrape a single license
```python
from scraper import fetch_website_contents

url = "https://www.abc.ca.gov/licensing/license-lookup/single-license/?RPTTYPE=12&LICENSE=675127"
content = fetch_website_contents(url)
print(content)
```

### Multi-page: Scrape all licenses from search results
```python
from scraper import find_abc_license_links, scrape_multiple_licenses, combine_results_for_llm

# Find all license links
search_url = "https://www.abc.ca.gov/licensing/licensing-reports/new-applications/?RPTTYPE=2&RPTDATE=12/01/2025"
license_links = find_abc_license_links(search_url)

# Scrape each license (limit to 20)
results = scrape_multiple_licenses(license_links[:20], delay=1)

# Combine for LLM processing
combined = combine_results_for_llm(results, max_chars=100000)
```

### Selenium: For JavaScript-rendered pages
```python
from scraper import scrape_abc_with_selenium

results = scrape_abc_with_selenium(search_url, max_listings=10)
```

## Configuration

In the notebook, adjust these values:

| Setting | Location | Description |
|---------|----------|-------------|
| `max_to_scrape` | Cell 23 | Number of licenses to scrape |
| `max_chars` | Cell 23 | Character limit for LLM input |
| `delay` | Cell 23 | Seconds between requests (be polite!) |

## Output Example

The AI extracts data into a structured table:

| Business Name | License # | Type | Address | Owner | Status |
|--------------|-----------|------|---------|-------|--------|
| M Zobeck Wines | 675127 | Winegrower | 2323B 4th St, Berkeley, CA | Vignoble Wine Co., LLC | Pending |

## Files

- `abc_license_scraper.ipynb` - Main notebook with all code
- `scraper.py` - Scraping functions (reusable)
- `requirements.txt` - Python dependencies
- `.env` - API keys (create this yourself)

## Notes

- Be respectful of the ABC website - use delays between requests
- Large scrapes (50+ licenses) take time and use API credits
- Some pages require Selenium if they use JavaScript rendering
