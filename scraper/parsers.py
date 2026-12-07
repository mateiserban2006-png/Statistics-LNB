from bs4 import BeautifulSoup

# cu ce incepe html ul si se termina
start = "', '"
end = "');"

# caracterele cu backslashuri
backslashes = [("\\n", "\n"), ('\\"', '"'), ("\\'", "'"), ("\\/", "/")]

# constante pt partea de standings
table_id = "mbt-v2-standings-long-table-0"
team_id = "team_id"
col_team = "Team"
col_games = "G"
col_wins = "W"
col_losses = "L"
col_points = "P"

# ia bucata de hmtl fara alte caractere in plus
def unwrap(text):
	# ia inceputul si sfarsitul de html si le verifica daca sunt bune
	start_html = text.find(start)
	end_html = text.rfind(end)

	if start_html == -1 or end_html == -1:
		return ""

	# ia bucata de html
	html = text[start_html + len(start):end_html]

	# inlocuieste caracterele cu backslash
	for old, new in backslashes:
		html = html.replace(old, new)

	return html


# face o lista de dictionare, unde fiecare dictionar e pt o echipa
def parse_standings(text):
	html = unwrap(text)
	soup = BeautifulSoup(html, "html.parser")

	# iau tabelul si il verific daca e bun
	table = soup.find("table", id=table_id)

	if table is None:
		return []

	# creez o lista in care le pun toate numele coloanelor din tabel
	names = []
	for th in table.find("thead").find_all("th"):
		names.append(th.get_text(strip=True))

	# punem pozitiile
	team_pos = names.index(col_team)
	games_pos = names.index(col_games)
	wins_pos = names.index(col_wins)
	losses_pos = names.index(col_losses)
	points_pos = names.index(col_points)

	# fac o lista pt toate echipele
	teams = []
	for row in table.find("tbody").find_all("tr"):
		# ia toate celulele de pe un rand
		cells = row.find_all("td")
		# linkul fiecarei echipe
		link = cells[team_pos].find("a")
		# idul fiecarei echipe
		id = link.get(team_id)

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
		team = {"id": id, "name": name, "played": games, "wins": wins, "losses": losses, "win_pct": win_pct, "points": points}
		# si il adauga in lista de echipe
		teams.append(team)

	# si returneaza lista cu datele fiecarei echipe
	return teams