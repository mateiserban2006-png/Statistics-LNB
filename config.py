"""Constante folosite de tot proiectul"""

API_URL = "https://widgets.baskethotel.com/widget-service/show"
API_KEY = "9c3622c013ca2f69e8c373ecbf5af38e180f6d7d"
LANG = "en"
LEAGUE_ID = "25493"
SEASON_ID = "133412" # id sezon 2026-2027
#SEASON_ID = "131194" # id sezon 2025-2026

# headere recomandate
HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Referer": "https://www.frbaschet.ro/",
}

DELAY = 1

# clasament (widget 301)
STANDINGS_STATE = "qYj+z1sTHWmY/DKJShlk6cGdTQg/8M5dwgruzTVRPXZhOjEwOntzOjE5OiJsZWFndWVfbGlua192aXNpYmxlIjtzOjE6IjAiO3M6MTc6InRlYW1fbGlua192aXNpYmxlIjtzOjE6IjEiO3M6MTQ6InRlYW1fbGlua190eXBlIjtzOjE6IjMiO3M6MTc6InRlYW1fbGlua19oYW5kbGVyIjtzOjEyOiJuYXZpZ2F0ZVRlYW0iO3M6OToibGVhZ3VlX2lkIjthOjE6e2k6MDtzOjU6IjI1NDkzIjt9czo5OiJzZWFzb25faWQiO3M6MDoiIjtzOjIxOiJzaG93X3Bvc2l0aW9uX2NoYW5nZXMiO3M6MToiMCI7czoyMDoic2hvd19zZWFzb25fc2VsZWN0b3IiO3M6MToiMSI7czo4OiJ0ZW1wbGF0ZSI7czoyOiJ2MiI7czoxNzoiaW1hZ2Vfc2VydmljZV91cmwiO3M6NDE6Imh0dHBzOi8vd2lkZ2V0cy5iYXNrZXRob3RlbC5jb20vaW1hZ2UucGhwIjt9"

# stats echipe/jucatori(cred) (widget 601)
STATS_STATE = "m6wK6ph8v6gq33Z36VQoz+oCu0owQeetjkHchd092WphOjE0OntzOjE5OiJsZWFndWVfbGlua192aXNpYmxlIjtzOjE6IjEiO3M6MTc6InRlYW1fbGlua192aXNpYmxlIjtzOjE6IjEiO3M6MTc6ImdhbWVfbGlua192aXNpYmxlIjtzOjE6IjEiO3M6MTk6InBsYXllcl9saW5rX3Zpc2libGUiO3M6MToiMSI7czo5OiJsZWFndWVfaWQiO2E6MTp7aTowO3M6NToiMjU0OTMiO31zOjk6InNlYXNvbl9pZCI7czowOiIiO3M6MTQ6ImdhbWVfbGlua190eXBlIjtzOjE6IjMiO3M6MTc6ImdhbWVfbGlua19oYW5kbGVyIjtzOjEyOiJuYXZpZ2F0ZUdhbWUiO3M6MTQ6InRlYW1fbGlua190eXBlIjtzOjE6IjMiO3M6MTc6InRlYW1fbGlua19oYW5kbGVyIjtzOjEyOiJuYXZpZ2F0ZVRlYW0iO3M6MTY6InBsYXllcl9saW5rX3R5cGUiO3M6MToiMyI7czoxOToicGxheWVyX2xpbmtfaGFuZGxlciI7czoxNDoibmF2aWdhdGVQbGF5ZXIiO3M6ODoidGVtcGxhdGUiO3M6MjoidjIiO3M6MTc6ImltYWdlX3NlcnZpY2VfdXJsIjtzOjQxOiJodHRwczovL3dpZGdldHMuYmFza2V0aG90ZWwuY29tL2ltYWdlLnBocCI7fQ=="

# codurile categoriilor
STAT_CATEGORIES = {
    "pts": "pts",
    "reb": "rt",
    "ast": "as",
    "stl": "st",
    "blk": "bl_fv",
    "three_made": "3m",
    "three_att": "3a",
    "ft_made": "1m",
    "ft_att": "1a"
}

# foldere
DATA_DIR = "data"
RAW_DIR = "data/raw"

# cheile din data.json, în ordinea coloanelor din CSV
TEAM_FIELDS = ["id", "name", "played", "wins", "losses", "win_pct", "points"]
PLAYER_FIELDS = [
    "id", "name", "team", "team_id", "games",
    "pts", "reb", "ast", "stl", "blk",
    "three_made", "three_att", "three_pct",
    "ft_made", "ft_att", "ft_pct",
]

# adresa serviciului de imagini, ceruta de widgeturi ca parametru
IMAGE_SERVICE_URL = "https://widgets.baskethotel.com/image.php"