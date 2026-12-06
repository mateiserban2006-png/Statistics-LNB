"""Client: descarca raspunsuri de la BasketHotel, cu cache"""

import os
import time
import requests
import config

TIMEOUT = 10
MAX_ATTEMPTS = 3

class FetchError(Exception):
    """Cererea a esuat"""

class Client:
    """Descarca raspunsuri de la BasketHotel si le pastreaza in RAW_DIR (cache)"""

    def __init__(self):
        os.makedirs(config.RAW_DIR, exist_ok=True)

    def get_standings(self):
        """Intoarce textul brut al clasamentului (widget 301)"""
        params = self._base_params("17-301-standings-container", "301", "table", config.STANDINGS_STATE)
        params["request[0][param][season_id]"] = config.SEASON_ID
        params["request[0][param][showTeamLogo]"] = ""
        params["request[0][param][teamLogoSize]"] = "20x20"
        return self._get_cached("standings.txt", params)

    def get_player_stats(self, stat_cat, page):
        """Intoarce textul brut al statisticilor jucatorilor (widget 600)"""
        params = self._base_params("17-600-tab-container", "600", "averages", config.STATS_STATE)
        params["request[0][param][use_advanced_filter]"] = "true"
        params["request[0][param][filter][stat_cat]"] = stat_cat
        params["request[0][param][filter][season_id]"] = config.SEASON_ID
        params["request[0][param][filter][stage_id]"] = ""
        params["request[0][param][filter][team_id]"] = ""
        params["request[0][param][filter][position]"] = ""
        params["request[0][param][page]"] = str(page)
        return self._get_cached(f"{stat_cat}_page{page}.txt", params)

    def _base_params(self, container, widget, part, state):
        """Parametrii comuni"""
        return {
            "api": config.API_KEY,
            "lang": config.LANG,
            "request[0][container]": container,
            "request[0][widget]": widget,
            "request[0][part]": part,
            "request[0][state]": state,
            "request[0][param][image_service_url]": config.IMAGE_SERVICE_URL,
        }

    def _get_cached(self, filename, params):
        """Citeste rasunsul din cache, daca nu exista il descarca si il salveaza"""
        path = os.path.join(config.RAW_DIR, filename)

        if os.path.exists(path):
            with open(path, "r", encoding="utf-8", newline="") as f:
                return f.read()

        text = self._fetch(params)

        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        return text

    def _fetch(self, params):
        """Face cererea cu incercari, ridica FetchError daca nu reuseste"""
        last_error = "nimic"

        for attempt in range(1, MAX_ATTEMPTS + 1):
            try:
                response = requests.get(config.API_URL, params=params, headers=config.HEADERS, timeout=TIMEOUT)
            except requests.exceptions.RequestException as error:
                #timeout/conexiune intrerupta
                last_error = str(error)
            else:
                if response.status_code == 200:
                    response.encoding = "utf-8"

                    if "MBT.API.triggerError" in response.text:
                        raise FetchError(f"serverul a raspuns cu eroarea: {response.text}")
                    
                    time.sleep(config.DELAY)
                    return response.text

                if 400 <= response.status_code < 500:
                    # eroare permanentă: degeaba reîncercăm
                    raise FetchError(f"cerere respinsă, cod {response.status_code}")

                last_error = f"cod {response.status_code}"

            if attempt < MAX_ATTEMPTS:
                time.sleep(config.DELAY)

        raise FetchError(f"{last_error} dupa {MAX_ATTEMPTS} incercari")