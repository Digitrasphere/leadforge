from typing import List, Dict
from bs4 import BeautifulSoup
import httpx

HEADERS = {"User-Agent": "LeadForgeBot/1.0"}

async def scrape_directory(url: str) -> List[Dict]:
    # Basic HTML extraction (placeholder for Playwright)
    async with httpx.AsyncClient(headers=HEADERS, timeout=20) as client:
        r = await client.get(url)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")
    # Dummy parse: extract anchors as "companies"
    leads = []
    for a in soup.select("a"):
        href = a.get("href") or ""
        text = (a.get_text() or "").strip()
        if text and href.startswith("http"):
            leads.append({"name": text[:60], "website": href})
    return leads[:50]
