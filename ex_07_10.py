import socket
import urllib.request
from bs4 import BeautifulSoup

mysock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
mysock.connect(('data.pr4e.org', 80))

cmd = 'GET http://data.pr4e.org/romeo.txt HTTP/1.0\r\n\r\n'
mysock.send(cmd.encode())

while True:
    data = mysock.recv(512)
    if not data:
        break
    print(data.decode(), end='')

mysock.close()

#URLLIB
url = input('Enter URL: ') or 'http://data.pr4e.org/page1.htm'
resp = urllib.request.urlopen(url)
html = resp.read()
print('Bytes:', html)
soup = BeautifulSoup(html, 'html.parser')
print('Beatiful Soup: ', soup)
links = soup.find_all('a')
print('Count: ', len(links))
for a in links:
    print(a.get('href'), '->', a.get_text(strip=True))