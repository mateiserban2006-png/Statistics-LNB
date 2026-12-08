# Statistics-LNB

Scraper in Python pentru Liga Nationala de Baschet Masculin (LNBM). Descarca clasamentul echipelor si statisticile jucatorilor, le salveaza in JSON si CSV si le afiseaza intr-un dashboard web

Proiect pentru cursul Python 101, realizat de Cotet Daniel Mihai si Serban Matei

## Cum rulezi proiectul

1. Instalare (o singura data):

   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Descarci datele:

   ```
   python main.py
   ```

   Rezultatele apar in folderul `data/` (`data.json`, `teams.csv`, `players.csv`)

3. Pornesti dashboard-ul:

   ```
   python -m http.server 8000
   ```

   Apoi deschizi `http://localhost:8000/web/` in browser

## Structura proiectului

| Fisier | Ce face |  |
|---|---|---|
| `config.py` | Contine constantele folosite in tot proiectul, precum adresa si cheia endpoint-ului BasketHotel, identificatorii ligii si ai sezonului, lista de statistici cerute si caile folderelor |  |
| `scraper/client.py` | Descarca raspunsurile de la endpoint-ul BasketHotel si le salveaza in cache (data/raw). Reincearca cererile esuate de maximum 3 ori, face pauza intre cereri si ridica FetchError cand serverul raspunde cu eroare, iar textul primit este cel folosit de catre parser |  |
| `scraper/parsers.py` | (de completat) |  |
| `scraper/storage.py` | (de completat) |  |
| `main.py` | (de completat) |  |
| `web/index.html` | Este dashboard-ul generat AI pentru afisarea coerenta a informatiilor intr-o pagina web |  |
| `data/data.json` | (de completat) | generat automat |
| `data/raw/` | Este folder-ul cache generat automat de catre client.py ce contine datele in format "raw" provenite de la endpoint-ul BasketHotel | generat automat, nu e pe Git |