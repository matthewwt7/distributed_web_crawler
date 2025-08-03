from fastapi import FastAPI
from pydantic import BaseModel
from crawler.worker import crawl

app = FastAPI()

class URLItem(BaseModel):
    url: str
    depth: int = 1

@app.post("/crawl/")
def start_crawl(item: URLItem):
    crawl.delay(item.url, item.depth)
    return {"message": "Crawl started"}
