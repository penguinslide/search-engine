import threading
import requests
import data
import config
import urllib.robotparser
import utils
import time

class Spider:
	def __init__(self, seeds: list[str], tokens: int):
		if len(seeds) < 1:
			print("no seeds")
			return

		self.tokens = tokens
		self.crawled_pages = set()
		self.page_queue = list(seeds)

		self.thread = threading.Thread(target=self.start)
		self.thread.start()

	def consume(self):
		self.tokens -= 1

		return self.page_queue.pop(0)

	def start(self):
		while True:
			result = self.crawl()

			if type(result) == str and result != "":
				print(f"crawler loop exit - {result}")
				break

			time.sleep(60 / config.CRAWLS_PER_MINUTE)

	def crawl(self):
		if self.tokens < 1:
			return "no tokens"
		elif len(self.page_queue) < 1:
			return "no queued pages"

		link = utils.normaliseURL(self.consume())
		hostname = utils.normaliseURL(utils.getHostname(link))

		if link in self.crawled_pages:
			return
		else:
			self.crawled_pages.add(link)

		robotParser = urllib.robotparser.RobotFileParser(hostname+"/robots.txt")
		robotParser.read()

		if robotParser.can_fetch("*", link):
			html = requests.get(link).text

			links = utils.extractLinks(html=html, baseURL=hostname)

			for sublink in links:
				sublink = utils.normaliseURL(sublink)

				if not sublink in self.crawled_pages and sublink not in self.page_queue:
					self.page_queue.append(sublink)

			text = utils.extractText(html)

			data.addDocument(link, utils.getTitle(html), text)
		else:
			pass
