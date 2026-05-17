import requests
import bs4
import json

KEYWORDS = ['дизайн', 'фото', 'web', 'python', 'Models', 'AI', 'LLM']
URL = 'https://habr.com/ru/articles/'

response = requests.get(URL)
soup = bs4.BeautifulSoup(response.text, features='lxml')

articles_block = soup.select_one('div.tm-articles-list')
articles_list = soup.select('div.article-snippet')
data = []

for articles in articles_list:
    link_title = articles.select_one('h2.tm-title')
    link = 'https://habr.com' + link_title.select_one('a')['href']
    title = link_title.select_one('span')
    time = articles.select_one('time')['title']

    for keyword in KEYWORDS:
        if keyword in title.text:
            data.append({
                'time': time,
                'title': title.text,
                'link': link,
            })
            print(f'Найдено ключевое слово "{keyword}"!')

        if keyword not in title.text:
            compile

with open('DATA.json', 'w', encoding='utf=8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    print(f'Данные по улючевому слову "{keyword}" записаны!')
