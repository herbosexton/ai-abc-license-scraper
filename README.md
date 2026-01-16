# AI ABC License Scraper (LLM Summarizer)

This project scrapes California ABC license data and uses an LLM (OpenAI API)
to summarize business information from each license detail page.

## What it does
- Takes an ABC license listing or license detail URL
- Fetches the page content (handles dynamic pages when needed)
- Extracts useful business/license info
- Sends the content to an OpenAI model for a clean summary
- Prints the summary in a readable format

## Why I built it
The ABC website shows license data in a table, and manually clicking each license
to collect details does not scale. This project automates that workflow.

## Tech Stack
- Python
- Jupyter Notebook
- Requests + BeautifulSoup (and Selenium when necessary)
- OpenAI API
- python-dotenv

## Setup
### 1) Install dependencies
```bash
pip install -r requirements.txt