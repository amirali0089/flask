import requests
import datetime


def fetch_url(url):
    response = requests.get(url)
    print(len(response.text))


urls = [
    'https://www.python.org/ ',
    'https://snapp.ir/',
    'https://www.digikala.com/',
    'https://shaparak.ir/',
    'https://www.aparat.com/aparat',
    'https://www.python.org/ ',
    'https://snapp.ir/',
    'https://www.digikala.com/',
    'https://shaparak.ir/',
    'https://www.aparat.com/aparat',
    'https://www.python.org/ ',
    'https://snapp.ir/',
    'https://www.digikala.com/',
    'https://shaparak.ir/',
    'https://www.aparat.com/aparat',
    'https://www.python.org/ ',
    'https://snapp.ir/',
    'https://www.digikala.com/',
    'https://shaparak.ir/',
    'https://www.aparat.com/aparat',
]
start = datetime.datetime.now()

for url in urls:
    fetch_url(url)

end = datetime.datetime.now()
print(end-start)
