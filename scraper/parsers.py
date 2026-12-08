from bs4 import BeautifulSoup

# cu ce incepe html ul si se termina
START = "', '"
END = "');"

# caracterele cu backslashuri
BACKSLASHES = [("\\n", "\n"), ('\\"', '"'), ("\\'", "'"), ("\\/", "/")]

# constante pt partea de standings
TABLE_ID = "mbt-v2-standings-long-table-0"
TEAM_ID = "team_id"
COL_TEAM = "Team"
COL_GAMES = "G"
COL_WINS = "W"
COL_LOSSES = "L"
COL_POINTS = "P"

# constante pt partea de stats la jucatori
PLAYER_STATS_ID = "mbt-v2-player-stats-averages-table"
PLAYER_ID = "player_id"
PLAYER_NAME = "Player"
PLAYER_TEAM = "Team"
PLAYER_GAMES = "Games"
PLAYER_AVERAGE = "Average"


def unwrap(text):
	"""Ia bucata de html fara alte caractere in plus"""
	# ia inceputul si sfarsitul de html si le verifica daca sunt bune
	start_html = text.find(START)
	end_html = text.rfind(END)

	if start_html == -1 or end_html == -1:
		return ""

	# ia bucata de html
	html = text[start_html + len(START):end_html]

	# inlocuieste caracterele cu backslash
	for old, new in BACKSLASHES:
		html = html.replace(old, new)

	return html


def parse_standings(text):
	"""Face o lista de dictionare, unde fiecare dictionar e pt o echipa"""
	html = unwrap(text)
	soup = BeautifulSoup(html, "html.parser")

	# iau tabelul si il verific daca e bun
	table = soup.find("table", id=TABLE_ID)

	if table is None:
		return []

	# creez o lista in care le pun toate numele coloanelor din tabel
	names = []
	for th in table.find("thead").find_all("th"):
		names.append(th.get_text(strip=True))

	# punem pozitiile
	team_pos = names.index(COL_TEAM)
	games_pos = names.index(COL_GAMES)
	wins_pos = names.index(COL_WINS)
	losses_pos = names.index(COL_LOSSES)
	points_pos = names.index(COL_POINTS)

	# fac o lista pt toate echipele
	teams = []
	for row in table.find("tbody").find_all("tr"):
		# ia toate celulele de pe un rand
		cells = row.find_all("td")
		# linkul fiecarei echipe
		link = cells[team_pos].find("a")
		# idul fiecarei echipe
		team_id = link.get(TEAM_ID)

		# datele unei echipe
		name = link.get_text(strip=True)
		games = int(cells[games_pos].get_text(strip=True))
		wins = int(cells[wins_pos].get_text(strip=True))
		losses = int(cells[losses_pos].get_text(strip=True))
		points = int(cells[points_pos].get_text(strip=True))

		# face procentajul de castig al echipei
		if games > 0:
			win_pct = round(wins / games * 100, 1)
		else:
			win_pct = None

		# face dictionarul unei echipe
		team = {"id": team_id, "name": name, "played": games, "wins": wins, "losses": losses, "win_pct": win_pct, "points": points}
		# si il adauga in lista de echipe
		teams.append(team)

	# si returneaza lista cu datele fiecarei echipe
	return teams


def parse_player_stats(text):
	"""Face o lista de dictionare, unde fiecare dictionar e pt un jucator"""
	html = unwrap(text)
	soup = BeautifulSoup(html, "html.parser")

	# iau tabelul si il verific daca e bun
	table = soup.find("table", id=PLAYER_STATS_ID)

	if table is None:
		return []

	# creez o lista in care le pun toate numele coloanelor din tabel
	names = []
	for th in table.find("thead").find_all("th"):
		names.append(th.get_text(strip=True))

	# punem pozitiile
	name_pos = names.index(PLAYER_NAME)
	team_pos = names.index(PLAYER_TEAM)
	games_pos = names.index(PLAYER_GAMES)
	avg_pos = names.index(PLAYER_AVERAGE)

	# fac o lista pt toti jucatorii
	players = []
	for row in table.find("tbody").find_all("tr"):
		# ia toate celulele de pe un rand
		cells = row.find_all("td")

		# linkul pt nume si id al fiecarui jucator
		link = cells[name_pos].find("a")
		# numele jucatorului
		name = link.get_text(strip=True)
		# idul fiecarui jucator
		player_id = link.get(PLAYER_ID)

		# linkul pt echipa si idul echipei al fiecarui jucator
		team_link = cells[team_pos].find("a")
		# echipa jucatorului
		team = team_link.get_text(strip=True)
		# idul echipei
		team_id = team_link.get(TEAM_ID)

		# meciurile fiecarui jucator
		games = int(cells[games_pos].get_text(strip=True))

		# averageul jucatorului
		average = cells[avg_pos].get_text(strip=True)
		if average == "":
			average = None
		else:
			average = float(average)

		# face dictionarul unui jucator
		player = {"id": player_id, "name": name, "team": team, "team_id": team_id, "games": games, "value": average}
		# si il adauga in lista de jucatori
		players.append(player)

	# si returneaza lista cu datele fiecarui jucator
	return players


def percentage(made, attempted, games):
	"""O functie care calculeaza procentajul pt aruncarile reusite"""
	# verifica daca lipsesc valori
	if made is None or attempted is None or games is None:
		return None

	# face totalul pe sezon
	total_made = round(made * games)
	total_attempted = round(attempted * games)

	# verifica daca e 0
	if total_attempted == 0:
		return None
	
	return round(total_made / total_attempted * 100, 1)


def merge_players(stats):
	"""Creeaza o lista in care lipeste statistici"""
	# face un dictionar pt fiecare jucator
	players = {}
	for stat, rows in stats.items():
		for row in rows:
			# ia idul jucatorului
			player_id = row["id"]
			if player_id not in players:
				players[player_id] = {"id": row["id"], "name": row["name"], "team": row["team"],
				                      "team_id": row["team_id"], "games": row["games"]}

			# adauga valoarea pt jucator
			players[player_id][stat] = row["value"]

	# completeaza categoriile care lipsesc si pune 0 la ele
	for player in players.values():
		for category in stats:
			if category not in player:
				player[category] = 0

		# calculeaza procentele pt aruncarile de 3p si freethrows
		player["three_pct"] = percentage(player.get("three_made"), player.get("three_att"), player["games"])
		player["ft_pct"] = percentage(player.get("ft_made"), player.get("ft_att"), player["games"])

	# returneaza lista de jucatori
	return list(players.values())