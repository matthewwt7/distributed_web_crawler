# distributed_web_crawler

A scalable, distributed web crawler built with Python, Celery, Redis, and FastAPI. Supports concurrent crawling, politeness rules, duplicate detection, and stores results in MongoDB.

## Features
- Distributed architecture using Celery and Redis
- Crawler engine with politeness (robots.txt), depth control
- URL deduplication with Bloom filter
- Frontend dashboard for live monitoring
- MongoDB storage for crawled data
