
from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
import os
from tavily import TavilyClient
from dotenv import load_dotenv
load_dotenv()
from rich import print




tavily = TavilyClient(
    api_key = os.getenv("TAVILY_API_KEY")
)

@tool
def web_search(query : str) -> str:
    """Search the web for  recent and realiable information on the topic, Returns Titles, URLs and snippets"""
    result = tavily.search(query = query, max_results = 5)
    
    out = []
    for r in result['results']:
        out.append(
            f"Title: {r['title']}\n URL: {r['url']}\n Snippet: {r['content'][:300]}\n"
        )
    return "\n---------\n".join(out)

# print(web_search("What is the news about war?"))
@tool
def scrape_url(url: str) -> str:
    """Scrape and return clean text from the given URL for deeper reading"""
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        }
        res = requests.get(url, timeout=10, headers=headers)
        res.raise_for_status() 
        soup = BeautifulSoup(res.text, "html.parser")

        for tag in soup(["script", "style", "nav", "footer", "header", "aside", "noscript"]):
            tag.decompose()
        text = soup.get_text(separator=" ", strip=True)
        return text[:3000]  

    except Exception as e:
        return f"Could not scrape URL: {str(e)}"


# print(scrape_url("https://news.az/tag/war"))
