import os

from crawlora_goldin import GoldinClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with GoldinClient(api_key=api_key) as client:
    search = client.search(keyword='Jordan')
    print('search', search)
    auctions = client.auctions()
    print('auctions', auctions)
