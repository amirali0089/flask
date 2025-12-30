import requests
import time
import threading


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
start = time.time()
threads = []


for url in urls:
    tr = threading.Thread(target=fetch_url, args=(url,))
    threads.append(tr)
    tr.start()


for thread in threads:
    thread.join()
end = time.time()
print(end-start)
