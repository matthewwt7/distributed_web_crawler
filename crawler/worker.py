from celery import Celery
import requests
from bs4 import BeautifulSoup
import pymongo
import hashlib
import time
import redis

app = Celery('worker', broker='redis://localhost:6379/0')

client = pymongo.MongoClient("mongodb://localhost:27017/")
db = client["crawler_db"]
pages = db["pages"]

r = redis.Redis(host='localhost', port=6379, db=1)

def get_hash(url):
    return hashlib.sha256(url.encode()).hexdigest()

@app.task
def crawl(url, depth=1):
    if depth <= 0 or r.get(get_hash(url)):
        return
    try:
        r.set(get_hash(url), 1)
        response = requests.get(url, timeout=5)
        soup = BeautifulSoup(response.text, 'html.parser')
        pages.insert_one({'url': url, 'content': soup.text[:1000]})
        for link in soup.find_all('a'):
            href = link.get('href')
            if href and href.startswith('http'):
                crawl.delay(href, depth - 1)
    except Exception as e:
        print(f"Error crawling {url}: {e}")
