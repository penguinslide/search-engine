from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin

bs4Features = "html.parser"

def clamp(n, min, max):
    if n < min:
        return min
    elif n > max:
        return max
    else:
        return n

def extractWords(html: str):
	doc = BeautifulSoup(html, bs4Features)
	text = doc.get_text(" ", True)
	
	return text.split()

def extractText(html: str):
	doc = BeautifulSoup(html, bs4Features)
	text = doc.get_text(" ", True)

	return normaliseText(text)

def extractLinks(html: str, baseURL):
	doc = BeautifulSoup(html, bs4Features)
	a = doc.find_all("a")
	links = []

	for e in a:
		href = e.get("href")

		if href:
			links.append(urljoin(baseURL, href))

	return links

def getTitle(html: str) -> str:
	doc = BeautifulSoup(html, bs4Features)

	for title in doc.find_all("title"):
		title = title.get_text()

		if title:
			return title

def getHostname(url: str) -> str:
	return urlparse(url).hostname

def normaliseURL(url: str) -> str:
	if not url.startswith("https://") and not url.startswith("http://"):
		url = "https://" + url

	if url.endswith("/"):
		url = url.rstrip("/")
	
	return url.rstrip("/").lower()

def normaliseText(text: str) -> str:
	return text.lower().strip("\n").strip("\t").strip(".")
