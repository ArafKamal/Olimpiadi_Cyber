import requests # per comunicare con i server
# Flag: qualcosa che devi trovare (vuln)

# sito da dove si vuole entrare
url = "https://web-01.challs.olicyber.it/"

# get significa ottenere una risorsa da un server
risultato = requests.get(url)

print(risultato.text) # ti da il contenuto del codice di risposta