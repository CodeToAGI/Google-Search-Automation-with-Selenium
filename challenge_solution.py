"""
CodeToAGI — Episode 53 Challenge
Automate Google Search and Scrape Top 5 Results using Selenium
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import csv

def google_search_scrape(query="Python web scraping tutorial"):
    print("🚀 Starting Google Search Scraper Challenge...\n")
    
    # Headless setup (recommended for challenge)
    options = Options()
    options.add_argument('--headless=new')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    service = Service()
    driver = webdriver.Chrome(service=service, options=options)
    
    try:
        print(f"🔍 Searching for: {query}")
        driver.get("https://google.com")
        
        # Wait for search box and type query
        search_box = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.NAME, "q"))
        )
        search_box.clear()
        search_box.send_keys(query)
        search_box.send_keys(Keys.RETURN)
        
        # Wait for search results to load
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "h3"))
        )
        
        # Scrape first 5 results
        titles = driver.find_elements(By.CSS_SELECTOR, "h3")[:5]
        links = driver.find_elements(By.CSS_SELECTOR, "a[href^='http']")[:5]
        
        results = []
        print("\n📊 Top 5 Search Results:\n")
        
        for i, (title, link) in enumerate(zip(titles, links), 1):
            title_text = title.text.strip()
            link_url = link.get_attribute("href")
            results.append([i, title_text, link_url])
            print(f"{i}. {title_text}")
            print(f"   {link_url}\n")
        
        # Save to CSV
        with open("google_search_results.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Rank", "Title", "URL"])
            writer.writerows(results)
        
        print(f"✅ Successfully saved {len(results)} results to 'google_search_results.csv'")
        return results
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        driver.quit()  # Always close the browser

if __name__ == "__main__":
    # You can change the search query here
    google_search_scrape("Best Python courses 2026")
