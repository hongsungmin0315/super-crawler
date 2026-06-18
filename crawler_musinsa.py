import requests
from bs4 import BeautifulSoup


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options


import time
from tqdm import tqdm
import pandas as pd

option = Options()
option.add_argument('--no-sandbox')
option.add_argument('--disable-dev-shm-usage')
option.add_argument('--disable-gpu')
option.add_argument('--enble-unsafe-swiftshader')


driver = webdriver.Chrome(options=option)
base_url = 'https://www.musinsa.com/categories/item/001'

driver.get(base_url)
time.sleep(2)
driver.execute_script('window.scrollTo(0, 2000)')
time.sleep(2)


items = driver.find_elements(By.CSS_SELECTOR, ".sc-bSFBcf.iEkOIH")
item_list = []


for item in items:
    try:
        a_tag = item.find_element(By.CSS_SELECTOR, "a[data-original-price]")
        
        
        name = a_tag.get_attribute("aria-label")
        name = (str(name).replace("상품상세로 이동", "").strip() if name else "이름없음")
       
        
        brand = a_tag.get_attribute("data-item-brand")
        brand = (str(brand).strip()if brand else "브랜드 없음")
        
        
        price = a_tag.get_attribute("data-price")
        price = (str(price).strip()if price else "가격 없음")
        
        
        link =  a_tag.get_attribute("href")
        link = (str(link).strip()if link else "링크 없음")
        
        print(f'''name: {name},
                 brand: {brand},
                 price : {price},
                 link : {link}''')
        
        
        item_list.append({
            '상품명' : name,
            '브랜드' : brand,
            '가격'   : price,
            '링크'   : link})


    except Exception as e:
        print(f"에러가 발생했습니다. : {e}")



driver.quit()
df = pd.DataFrame(item_list)
df.to_csv('./crawling_musinsa.csv', index=False, encoding='utf-8-sig')











