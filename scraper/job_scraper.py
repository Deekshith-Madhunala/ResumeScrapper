# scraper/job_scraper.py
import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/117.0 Safari/537.36"
}

def scrape_job_description(url: str) -> str:
    """
    Scrape job description from the given URL with site-specific rules.
    Returns clean JD text only.
    """
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        jd_text = ""

        # Detect the site and scrape accordingly
        if "linkedin.com" in url:
            element = soup.select_one("div.description__text, div.jobs-description-content__text")
            if element:
                jd_text = element.get_text(separator="\n", strip=True)

        elif "indeed.com" in url:
            element = soup.select_one("div#jobDescriptionText")
            if element:
                jd_text = element.get_text(separator="\n", strip=True)

        elif "greenhouse.io" in url:
            element = soup.select_one("div.section.body")
            if element:
                jd_text = element.get_text(separator="\n", strip=True)

        elif "lever.co" in url:
            element = soup.select_one("div.content")
            if element:
                jd_text = element.get_text(separator="\n", strip=True)

        # Fallback: grab all text (less clean)
        if not jd_text:
            jd_text = soup.get_text(separator="\n", strip=True)

        # Optional: remove excessive newlines
        jd_text = "\n".join([line.strip() for line in jd_text.splitlines() if line.strip()])

        return jd_text[:20000]  # limit to 20k chars

    except Exception as e:
        return f"[Error scraping {url}]: {e}"
