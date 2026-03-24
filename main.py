from scraper import scraper
from save import save

keyword = input("Enter Job Name: ")

jobs = scraper(keyword=keyword)

if jobs:
    save(jobs)