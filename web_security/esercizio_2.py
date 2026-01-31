import requests

# link
url = "https://web-02.challs.olicyber.it/server-records"

# Parametri di quello che devo trovare
parametri = {"id": "flag"}

# params = per dare i parametri la , per aggiungere questa sezione
risultato = requests.get(url,params=parametri)

print(risultato.text)