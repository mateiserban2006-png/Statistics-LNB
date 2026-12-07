import csv
import json
import os
from datetime import datetime

# constante
ENCODING = "utf-8"
JSON_TAB = 4

def save_csv(rows, path, fields):
	"""Scrie o lista de dictionare intr un fisier csv"""
	# da folderul pt fisier
	folder = os.path.dirname(path)

	# il creeaza daca exista
	if folder:
		os.makedirs(folder, exist_ok=True)

	# deschide fisierul ca sa scrie in el
	with open(path, "w", encoding=ENCODING, newline="") as f:
		# creeaza scriitorul pt csv
		writer = csv.DictWriter(f, fieldnames=fields)
		# scrie antetul
		writer.writeheader()
		# scrie liniile
		writer.writerows(rows)


def save_json(teams, players, path):
	"""Scrie echipele, jucatorii si ora rularii intr un fisier json"""
	# da folderul pt fisier
	folder = os.path.dirname(path)

	# il creeaza daca exista
	if folder:
		os.makedirs(folder, exist_ok=True)

	# face un dictionar cu toate datele
	data = {"scraped_at": datetime.now().isoformat(timespec="seconds"), "teams": teams,
	        "players": players}

	# deschide fisierul ca sa scrie in el
	with open(path, "w", encoding=ENCODING) as f:
		json.dump(data, f, ensure_ascii=False, indent=JSON_TAB)