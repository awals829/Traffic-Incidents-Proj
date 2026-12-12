import ingest as ing

page = ing.fetch(0, limit=3)
print(f"page variabe used for fetch result tests")
print('-' * 30)
print(f"Data type of page: {type(page)}")
print(f"Length of page: {len(page)}")
print(f"Columns of page: {list(page[0])}")
print({k: type(v).__name__ for k, v in page[0].items()})

OFFSET = 65_880
LIMIT = None
print(f"offset size: {OFFSET}, Limit size: {LIMIT}")
page = ing.fetch(OFFSET)
print(f"Result:\n{page}")
print(f"Length of page result: {len(page)}")

ing.BASE_URL = "https://data.calgary.ca/resource/xxxx-xxxx.json"
ing.fetch(0)   # should raise requests.HTTPError (404) because of your raise line