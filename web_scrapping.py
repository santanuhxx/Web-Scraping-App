import streamlit as st
import requests
from bs4 import BeautifulSoup

def scrape(url):
    try:
        r = requests.get(url)
        soup = BeautifulSoup(r.text, 'html.parser')
        title = soup.title.string if soup.title else "No title"
        paras = [p.get_text(strip=True) for p in soup.find_all('p')]
        if not paras:
            paras = [soup.get_text()]
        return title, paras
    except:
        return "Error", ["Something went wrong"]

st.title("Web Scraping App")
st.write("Put any website link below and get the title and contents.")

link = st.text_input("Website URL")

if st.button("Get Content") and link:
    t, p = scrape(link)
    st.write("**Title:**", t)
    st.write("**Contents:**")
    for i in p:
        st.write(i)
