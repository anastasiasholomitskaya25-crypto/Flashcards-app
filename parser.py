import requests
from bs4 import BeautifulSoup
import pypdf
def get_text_from_url(url):
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(response.text, "html.parser")
    paragraph = soup.find_all("p")
    text_list = []
    for i in paragraph:
        text_list.append(i.get_text())
    full_text = "\n".join(text_list)
    return(full_text)
def get_text_from_pdf(file):
    reader = pypdf.PdfReader(file)
    text_list = []
    for i in reader.pages:
        text_list.append(i.extract_text())
    full_text = "\n".join(text_list)
    return(full_text)
print(get_text_from_pdf)


