from bs4 import BeautifulSoup
import requests
import pandas as pd
import re
from html import unescape


def clean_text(text):
    if not text:
        return ""
     
    text = unescape(text)

    text = re.sub(r'\s+','', text)


def crawling_data(search_word):



    base_url = 'https://www.saramin.co.kr/zf_user/search'
    headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/126.0.0.0 Safari/537.36"
            ),
            "Accept-Language": "ko-KR,ko;q=0.9,en;q=0.8",
        }


    response = requests.get(base_url, 
                            headers=headers,
                            params={'searchword':'search_word'},
                            timeout=10)
    soup = BeautifulSoup(response.text, 'html.parser')
    # print(response.text)

    rows = []

    for item in soup.select('div.item_recruit'):
        corp_name = item.select_one('div.area_corp')

        job_area = item.select_one('div.area_job')

        job_title = item.select_one('.job_tit')

        conditions = job_area.select_one('.job_condition')
        location = ''
        condition1 = ''
        if conditions:
            span = conditions.select('span')
            if len(span) > 0:
                location = span[0].get_text(strip=True)
            if len(span) > 1:
                condition1 = span[1].get_text(strip=True)  

        job_sector = job_area.select_one('.job_sector')
        job_sector = (job_sector.get_text(strip=True)if job_sector else "")

        job_title = clean_text(job_title)
        location = clean_text(location)
        condition1 = clean_text(condition1)
        job_sector = clean_text(job_sector)
        corp_name = clean_text(corp_name)
        
        rows.append({'공고이름' : job_title,
                    '회사위치' : location,
                    '조건1' : condition1,
                    '조건2' : job_sector,
                    '회사이름' : corp_name})

    df = pd.DataFrame(rows)
    print(df)
# df.to_csv('./crawling_saramin.csv', index=False, encoding='utf-8-sig')


if __name__ == '__main__':
    crawling_data('인공지능')



