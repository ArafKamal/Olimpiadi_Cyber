import requests

# Link
url = "https://web-04.challs.olicyber.it/users"

# Accept un dato dell'header, ci sono molti formati, mando una richiesta chiedendo il formato accettabile
oggetto = {"Accept": "application/xml"} # param 1: nome del header, param 2: nome di quello che si vuole

risultato = requests.get(url,headers=oggetto)
print(risultato.text)