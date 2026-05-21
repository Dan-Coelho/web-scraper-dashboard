"""Web Scraper - Coleta dados públicos da web"""
import requests
from bs4 import BeautifulSoup
import pandas as pd
import json
from datetime import datetime

def scrape_example_data():
    """
    Exemplo de scraper para dados públicos.
    Modifique a URL e os seletores conforme necessário.
    """
    # Exemplo: scraping de notícias
    url = "https://www.example.com"
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Ajuste os seletores para o site alvo
    articles = []
    for item in soup.select('article') or soup.select('div.content'):
        title = item.get_text(strip=True)
        articles.append({'title': title, 'scraped_at': datetime.now().isoformat()})
    
    df = pd.DataFrame(articles)
    df.to_csv('scraped_data.csv', index=False)
    return df

if __name__ == "__main__":
    print("Iniciando scraping...")
    df = scrape_example_data()
    print(f"✓ Coletados {{len(df)}} registros")
    print(df.head())
