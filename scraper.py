import requests
from bs4 import BeautifulSoup

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

def scraper(keyword= '' , location=''):
    url = f"https://it.pracuj.pl/praca/{keyword};kw"

    response = requests.get(url, headers= HEADERS)
    soup = BeautifulSoup(response.text, 'html.parser')

    jobs = []
    listings = soup.find_all('div' , {'data-test': 'default-offer'})

    for job in listings:
        title = job.find('h2', {'data-test': 'offer-title'})
        company = job.find('h3', {'data-test': 'text-company-name'})
        location = job.find('h4', {'data-test': 'text-region'})
    jobs.append({
            'title': title.text.strip() if title else None,
            'company': company.text.strip() if company else None,
            'location': location.text.strip() if location else None,
        })
    return jobs