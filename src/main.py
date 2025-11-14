import data
import spider
import config

def main():
	tokens = int(input("How many pages do you want to crawl? "))
	spider.Spider(config.SEEDS,tokens,)
	
	while True:
		data.search(input("search > "))

if __name__ == "__main__":
	main()
