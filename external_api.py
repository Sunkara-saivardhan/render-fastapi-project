'''import requests
url="https://jsonplaceholder.typicode.com/posts"
response= requests.get(url)
data=response.json()
print(data)'''

from fastapi import FastAPI,HTTPException
import requests

app=FastAPI()

@app.get("/posts")
def get_posts():
    url="https://jsonplaceholder.typicode.com/posts"
    response=requests.get(url)
    data=response.json()
    return data

@app.get("/posts/{post_id}")
def get_id(post_id: int):
    url="https://jsonplaceholder.typicode.com/posts/{post_id}"
    response=requests.get(url)
    if response.status_code!=200:
        raise HTTPException(status_code=400, detail="not found")
        
    data=response.json()
    return data


#web crawling
from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup

app=FastAPI()

@app.get("/news")
def get_news():
    url="https://indianexpress.com/"
    response=requests.get(url)
    soup= BeautifulSoup(response.text,"html.parser")
    title=[]
    for item in soup.find_all("a",class_="titleline"):
        title.append(item.text)
        
    return {
        "news":title
    }