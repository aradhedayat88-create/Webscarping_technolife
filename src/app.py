import streamlit as st
import requests
from bs4 import BeautifulSoup

st.title("Technolife Laptop Web Scraping")
url = "https://www.technolife.com/category/laptop-equipment/laptop/brand-asus?ordering=price-desc"
response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")

full_page = soup.select("div.px-4.mx-auto.w-full")
upper_section = soup.select("ul.flex.h-full.gap-3")
descriptions = soup.select("section.relative.w-full h2")
prices = soup.select("section.relative.w-full div.flex.justify-end p")
images = soup.select("section.relative.w-full a img")
base_url = 'https://www.technolife.com'
links = soup.select("div.relative.mx-auto a")



for img in images:
    src = img.get('src')
    full_img_url = base_url + src
    file_name = src.split('/')[-1]
    with open(f'./images/{file_name}', 'wb') as output:
        r = requests.get(full_img_url)
        output.write(r.content)




cols = st.columns(5)
for i in range(5):
    full_src = ''
    with cols[i]:
        full_src = base_url + images[i].get('src')

        r = requests.get(full_src)
        st.image(r.content, width='content')
        st.write(f'توضیح: {descriptions[i].get_text()}')
        st.write(f'قیمت: {prices[i].get_text()}')




