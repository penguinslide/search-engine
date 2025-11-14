import threading
import config
import utils
import json
import os

data = {}

dataLock = threading.Lock()

def search(query: str):
	splitQuery = query.split()

	if len(splitQuery) < 1:
		return

	if not splitQuery[0] in data:
		return

	candidates = list(data[splitQuery[0]].keys())
	results = {}
	
	for i in range(config.MAX_RESULTS):
		if len(candidates) < 1:
			break

		url = candidates.pop(0)
		floats = []
		valid = True

		for word in splitQuery:
			if url in data[word]:
				floats.append(data[word][url])
			else:
				valid = False
				break

		if valid:
			results[url] = sum(floats) / len(floats)

	return results


def makeWordsDict(text: str):
	frequencies = {}
	splitText = text.split()
	
	for word in splitText:
		if word in frequencies:
			frequencies[word] += 1
		else:
			frequencies[word] = 1

		frequencies[word] = utils.clamp(frequencies[word] / len(splitText), 0, 1)

	return frequencies

def addDocument(url: str, title: str, text: str):
	global data

	wordDict = makeWordsDict(text)

	with dataLock:
		for word in wordDict:
			value = wordDict[word]

			if word in data:
				data[word][url] = value
			else:
				data[word] = {url: value,}

		saveData()

def loadData():
	global data

	if not os.path.exists(config.DATA_FILE_PATH) or not os.path.isfile(config.DATA_FILE_PATH):
		return

	with open(config.DATA_FILE_PATH, "r") as dataFile:
		read = dataFile.read()

		if len(read) > 0:
			data = json.loads(read)

def saveData():
	with open(config.DATA_FILE_PATH, "w") as dataFile:
		dataFile.write(json.dumps(data, indent=4))

loadData()
