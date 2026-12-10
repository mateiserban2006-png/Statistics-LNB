# Statistics-LNB

Scraper in Python pentru Liga Nationala de Baschet Masculin (LNBM). Descarca clasamentul echipelor si statisticile jucatorilor, le salveaza in JSON si CSV si le afiseaza intr-un dashboard web.

Proiect pentru cursul Python 101, realizat de Cotet Daniel Mihai si Serban Matei

## Cum rulezi proiectul

Ai nevoie de Python 3.10 sau mai nou

1. Instalare (o singura data):

   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

   Daca PowerShell nu permite activarea venv-ului, ruleaza intai:

   ```
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
   ```

2. Descarci datele:

   ```
   python main.py
   ```

   Dureaza aproximativ un minut, pentru ca la fiecare rulare datele sunt descarcate din nou de pe site. Rezultatele apar in folderul `data/` (`data.json`, `teams.csv`, `players.csv`)

3. Pornesti dashboard-ul, din folderul proiectului:

   ```
   python -m http.server 8000
   ```

   Apoi deschizi `http://localhost:8000/web/` in browser. Serverul ramane pornit cat timp terminalul e deschis si se opreste cu `Ctrl+C`

## Structura proiectului

| Fisier | Ce face | Observatii |
|---|---|---|
| `config.py` | Contine constantele folosite in tot proiectul, precum adresa si cheia endpoint-ului BasketHotel, identificatorii ligii si ai sezonului, lista de statistici cerute si caile folderelor |  |
| `scraper/client.py` | Descarca raspunsurile de la endpoint-ul BasketHotel si le salveaza in cache (data/raw). Reincearca cererile esuate de maximum 3 ori, face pauza intre cereri si ridica FetchError cand serverul raspunde cu eroare, iar textul primit este cel folosit de catre parser |  |
| `scraper/parsers.py` | Extrage din raspunsurile primite tabelul clasamentului si tabelele cu statisticile jucatorilor. Uneste toate categoriile intr-o singura fisa pe jucator, legand datele prin id, si calculeaza procentele la aruncari |  |
| `storage.py` | Salveaza datele pe disc. `save_csv` scrie echipele si jucatorii in fisiere CSV, iar `save_json` pune toate datele in `data.json`, impreuna cu ora rularii. Daca folderul nu exista, il creeaza |  |
| `main.py` | Punctul de pornire al programului. Sterge cache-ul vechi, descarca clasamentul si toate paginile de statistici, le trece prin parsere si salveaza rezultatele in `data/`. Daca descarcarea esueaza, afiseaza eroarea si pastreaza datele vechi |  |
| `web/index.html` | Este dashboard-ul generat AI pentru afisarea coerenta a informatiilor intr-o pagina web | citeste `data/data.json` |
| `requirements.txt` | Bibliotecile necesare: `requests` si `beautifulsoup4` |  |
| `data/data.json` | Datele finale folosite de dashboard: ora rularii, echipele si jucatorii | generat automat |
| `data/teams.csv`, `data/players.csv` | Aceleasi date sub forma de tabel, pot fi deschise in Excel | generat automat |
| `data/raw/` | Este folderul cache generat automat de catre client.py ce contine datele in format "raw" provenite de la endpoint-ul BasketHotel. Este sters si refacut la fiecare rulare a `main.py` | generat automat, nu e pe Git |

## Sursa datelor

Datele sunt luate din widgeturile BasketHotel folosite pe frbaschet.ro, site-ul Federatiei Romane de Baschet
