from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def scraper(keyword= ''):
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    url = f"https://it.pracuj.pl/praca/{keyword};kw"
    driver.get(url)
    time.sleep(3)
    
    jobs = []
    listings = driver.find_elements(By.CSS_SELECTOR, '[data-test="default-offer"]')
    
    for job in listings:
        try:
            title = job.find_element(By.CSS_SELECTOR, '[data-test="offer-title"]').text
            company = job.find_element(By.CSS_SELECTOR, '[data-test="text-company-name"]').text
            location = job.find_element(By.CSS_SELECTOR, '[data-test="text-region"]').text
        except:
            continue
            
        jobs.append({
            'title': title,
            'company': company,
            'location': location
        })
    
    driver.quit()
    return jobs