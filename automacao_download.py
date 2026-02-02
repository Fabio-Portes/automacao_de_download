'''import wget

link = "https://disk.sample.cat/samples/csv/sample-1.csv"

try: 
    wget.download(link) 
    
except Exception as e:
    print("Erro ao baixar:", e)'''

import requests

url = "https://disk.sample.cat/samples/csv/sample-1.csv"
response = requests.get(url)

if response.status_code == 200:
    with open("sample-1.csv", "wb") as f:
        f.write(response.content)
else:
    print("Erro HTTP:", response.status_code)
