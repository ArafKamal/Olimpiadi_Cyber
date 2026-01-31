import requests

url1 = "https://web-06.challs.olicyber.it/token"
url2 = "https://web-06.challs.olicyber.it/flag"

# Quando invii una richiesta che usa cookies, devi memorizzare la sessione
sessione = requests.Session() # requests.Session, serve per la sessione del cookie

# si usa sessione.get dato che cambia ogni volta, quindi non si usa quella del sito diretto
sessione.get(url1) # Per prendere il token
risultato = sessione.get(url2) # riesco ad accedere perchè ho preso il token

print(risultato.text)
