import requests

url = "https://web-05.challs.olicyber.it/flag"

oggetto = {"admin": "password"}

# Cookies sono informazioni aggiuntive dell'header
risultato = requests.get(cookies=oggetto)
print(risultato.text)
