import os
import shutil

# constante si functii din alte fisiere
from config import STAT_CATEGORIES, DATA_DIR, TEAM_FIELDS, PLAYER_FIELDS, RAW_DIR
from scraper.client import Client, FetchError
from scraper.parsers import parse_standings, parse_player_stats, merge_players
from storage import save_csv, save_json

# o constanta ca sa fim siguri ca nu s prea multe pagini
MAX_PAGES = 25

# o constanta pt nr max de jucatori de pe o pagina
PAG_PLAYERS = 20

def get_teams(client):
	"""Returneaza lista de echipe"""
	# ia textul
	text = client.get_standings()
	# ia echipele
	teams = parse_standings(text)

	# returneaza lista de echipe
	return teams


def get_players(client):
	"""Returneaza statisticile pt fiecare jucator"""
	# creeaza un dictionar pt statistici
	stats = {}
	for key, code in STAT_CATEGORIES.items():
		# face o lista cu toti jucatorii din aceasta categorie
		all_players = []

		for page in range(MAX_PAGES):
			# sare peste pagina 1 ca e aceeasi cu pagina 0
			if page == 1:
				continue

			# ia pagina si o parseaza
			text = client.get_player_stats(code, page)
			rows = parse_player_stats(text)

			# verifica daca pagina e goala
			if not rows:
				break

			# adauga jucatorii
			all_players.extend(rows)

			# verifica daca e ultima pagina
			if len(rows) < PAG_PLAYERS:
				break

		# adauga lista in dictionar de stats
		stats[key] = all_players

	# returneaza statisticile
	return merge_players(stats)

def main():
	"""Main"""
	# sterge vechile date ca sa poata sa le ia pe alea noi
	shutil.rmtree(RAW_DIR, ignore_errors=True)

	client = Client()

	try:
		# ia echipele si jucatorii
		teams = get_teams(client)
		players = get_players(client)
	except FetchError as e:
		# daca nu a mers da un print la msj si se inchide
		print("Eroare la descarcare:", e)
		return

	# salveaza datele
	save_csv(teams, os.path.join(DATA_DIR, "teams.csv"), TEAM_FIELDS)
	save_csv(players, os.path.join(DATA_DIR, "players.csv"), PLAYER_FIELDS)
	save_json(teams, players, os.path.join(DATA_DIR, "data.json"))

	# da un print la un msj sa vada ca merge, de debug 
	print("Echipe:", len(teams), "| Jucatori:", len(players))


# apeleaza mainul
if __name__ == "__main__":
	main()