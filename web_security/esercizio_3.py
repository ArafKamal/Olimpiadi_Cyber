import requests

# Link
url = "https://web-03.challs.olicyber.it/flag"

# Parametri
parametri = {"X-Password": "admin"}

# headers, sono tutti i valori metadati che si trovano anche nel html parte superiore
risultato = requests.get(url,headers=parametri)
print(risultato.text)