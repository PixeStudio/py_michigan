import xml.etree.ElementTree as ET

data = '''
<person>
    <name>Chuck</name>
    <phone> +1 123 456 789</phone>
    <email hide="yes"/>
</person>'''

tree = ET.fromstring(data)
print('Name: ', tree.find('name').text)
print('Attr: ', tree.find('email').get('hide'))

#===============================================#

import urllib.request

url = input('Enter URL: ') or 'http://data.pr4e.org/page1.htm'
resp = urllib.request.urlopen(url)
data = resp.read()

charset = resp.headers.get_content_charset() or 'utf-8'
html = data.decode(charset, errors='replace')

print('Status: ', resp.getcode())
print('Content-Type: ', resp.headers.get("Content-Type"))
print('--------HTML--------')
print(html[:300])

with open('download.html', 'w', encoding='utf-8') as f:
    f.write(html)
print('Saved to download.html')


#===============================================#


