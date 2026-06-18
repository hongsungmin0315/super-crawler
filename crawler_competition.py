import requests
from bs4 import BeautifulSoup
from selenium import webdriver

import time
from tqdm import tqdm

import pandas as pd

max_pages = int(input('몇 페이지까지 크롤링할까요?\n'))
all_corpus = []

for page in tqdm(range(1, max_pages+1), desc='크롤링 진행중......'):
    
    url = f'https://www.cheongwon.go.kr/portal/petition/open/view?pageIndex={page}'

    response = requests.get(url)

    soup = BeautifulSoup(response.text, 'html.parser')

    category = soup.find_all('span', class_ = 'category')
    subject = soup.find_all('span', class_ = 'subject')
    petition = soup.find_all('span', class_ = 'text')
    # print(category, subject, petition)
    corpus = []
    for c, s, t in zip(category, subject, petition):
        corpus.append([c.text, s.text, t.text])


    all_corpus.extend(corpus)
    time.sleep(2)

df = pd.DataFrame(all_corpus , columns=['카테고리', '제목', '청원내용'])
df.to_csv('./crawling_sample.csv', index=False, encoding='utf-8-sig')