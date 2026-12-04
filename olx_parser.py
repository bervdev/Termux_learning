from curl_cffi import requests
from bs4 import BeautifulSoup

url = "https://www.olx.kz/aktau/q-видеокарта"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36'
}

print(f"Ищем на OLX: {url}\n")

try:
    response = requests.get(url, headers=headers, timeout=10, impersonate="chrome")
    
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Находим все карточки товаров
        items = soup.find_all('div', {'data-cy': 'l-card'})
        print(f"Найдено объявлений: {len(items)}\n")
        
        # Проходимся по первым 5
        for item in items[:5]:
            # Ищем заголовок и цену (с проверкой на разные теги)
            title_tag = item.find('h4') or item.find('h6')
            price_tag = item.find('p', {'data-testid': 'ad-price'})
            link_tag = item.find('a')
            
            title = title_tag.text.strip() if title_tag else "Без названия"
            price = price_tag.text.strip() if price_tag else "Цена не указана"
            link = "https://www.olx.kz" + link_tag['href'] if link_tag else "Нет ссылки"
            
            print(f"Название: {title}")
            print(f"Цена: {price}")
            print(f"Ссылка: {link}")
            print("-" * 40)
            
    else:
        print(f"Ошибка доступа: {response.status_code}")
        
except Exception as e:
    print(f"Ошибка: {e}")
