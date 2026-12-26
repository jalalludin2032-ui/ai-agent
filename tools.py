import requests
import math
import re

HEADERS = {"User-Agent": "FreeAIAgent/1.0"}

# ---------- 1. WEATHER ----------
def get_weather(city: str):
    try:
        geo = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": city, "count": 1},
            timeout=10
        ).json()
        if "results" not in geo or not geo["results"]:
            return f"Sorry, I couldn't find the city '{city}'."

        lat = geo["results"][0]["latitude"]
        lon = geo["results"][0]["longitude"]
        name = geo["results"][0]["name"]

        weather = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={"latitude": lat, "longitude": lon, "current_weather": "true"},
            timeout=10
        ).json()

        cw = weather.get("current_weather", {})
        return f"Weather in {name}: {cw.get('temperature')}°C, wind {cw.get('windspeed')} km/h."
    except Exception as e:
        return f"Weather error: {e}"


# ---------- 2. CALCULATOR ----------
def calculator(expression: str):
    try:
        allowed = re.fullmatch(r"[0-9+\-*/(). %^]+", expression.strip())
        if not allowed:
            return "I can only calculate math expressions like 25 * 48."
        expr = expression.replace("^", "**").replace("%", "/100")
        result = eval(expr, {"__builtins__": None, "math": math}, {})
        return f"Result: {result}"
    except Exception:
        return "Could not calculate that expression."


# ---------- 3. CURRENCY ----------
def convert_currency(amount: float, from_cur: str, to_cur: str):
    try:
        from_cur = from_cur.upper().replace("$", "USD").replace("€", "EUR")
        to_cur = to_cur.upper()
        res = requests.get(
            "https://api.frankfurter.app/latest",
            params={"amount": amount, "from": from_cur, "to": to_cur},
            headers=HEADERS,
            timeout=10
        )
        res.raise_for_status()
        data = res.json()
        rates = data.get("rates", {})
        if not rates:
            return f"Could not convert {from_cur} to {to_cur}. Supported: USD, EUR, GBP, JPY, etc."
        target = list(rates.keys())[0]
        return f"{amount} {from_cur} = {rates[target]} {target}"
    except Exception as e:
        return f"Currency error: {e}"


# ---------- 4. DICTIONARY ----------
def define_word(word: str):
    try:
        res = requests.get(
            f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}",
            headers=HEADERS,
            timeout=10
        )
        res.raise_for_status()
        data = res.json()
        if isinstance(data, list) and data:
            meanings = data[0].get("meanings", [])
            if meanings:
                definition = meanings[0]["definitions"][0]["definition"]
                return f"{word}: {definition}"
        return f"No definition found for '{word}'."
    except Exception as e:
        return f"Dictionary error: {e}"


# ---------- 5. WIKIPEDIA ----------
def wikipedia_summary(topic: str):
    try:
        topic = topic.strip().replace(" ", "_")
        res = requests.get(
            f"https://en.wikipedia.org/api/rest_v1/page/summary/{topic}",
            headers=HEADERS,
            timeout=10
        )
        res.raise_for_status()
        data = res.json()
        if "extract" in data:
            return data["extract"]
        return f"No Wikipedia article found for '{topic}'."
    except Exception as e:
        return f"Wikipedia error: {e}"


# ---------- 6. COUNTRY ----------
def country_info(country: str):
    try:
        country = country.strip().title()
        # Try fullText first
        res = requests.get(
            f"https://restcountries.com/v3.1/name/{country}?fullText=true",
            headers=HEADERS,
            timeout=10
        )
        if res.status_code != 200:
            res = requests.get(
                f"https://restcountries.com/v3.1/name/{country}",
                headers=HEADERS,
                timeout=10
            )
        res.raise_for_status()
        data = res.json()
        if isinstance(data, list) and data:
            c = data[0]
            name = c.get("name", {}).get("common")
            capital = ", ".join(c.get("capital", []))
            population = c.get("population")
            region = c.get("region")
            return f"{name}: capital {capital}, population {population:,}, region {region}."
        return f"No country found for '{country}'."
    except Exception as e:
        return f"Country error: {e}"


# ---------- 7. JOKES / ADVICE / CAT FACTS ----------
def get_joke():
    try:
        # Safe categories only (no dark/racist/sexist jokes)
        categories = ["Programming", "Misc", "Pun", "Spooky", "Christmas"]
        res = requests.get(
            "https://v2.jokeapi.dev/joke/" + ",".join(categories) + "?type=twopart&blacklistFlags=religious,racist,sexist,explicit",
            headers=HEADERS,
            timeout=10
        )
        res.raise_for_status()
        data = res.json()
        if data.get("type") == "twopart":
            return f"{data.get('setup')} ... {data.get('delivery')}"
        return data.get("joke", "No joke found.")
    except Exception as e:
        return f"Joke error: {e}"
def get_advice():
    try:
        res = requests.get(
            "https://api.adviceslip.com/advice",
            headers=HEADERS,
            timeout=10
        )
        res.raise_for_status()
        data = res.json()
        return data.get("slip", {}).get("advice", "No advice found.")
    except Exception as e:
        return f"Advice error: {e}"

def get_cat_fact():
    try:
        res = requests.get(
            "https://catfact.ninja/fact",
            headers=HEADERS,
            timeout=10
        )
        res.raise_for_status()
        data = res.json()
        return data.get("fact", "No cat fact found.")
    except Exception as e:
        return f"Cat fact error: {e}"


# ---------- 8. MUSEUM ART ----------
def search_art(query: str):
    try:
        res = requests.get(
            "https://api.artic.edu/api/v1/artworks/search",
            params={"q": query, "limit": 1},
            headers=HEADERS,
            timeout=10
        )
        res.raise_for_status()
        data = res.json().get("data", [])
        if data:
            return f"Art found: {data[0].get('title')}"
        return "No artwork found."
    except Exception as e:
        return f"Art error: {e}"
