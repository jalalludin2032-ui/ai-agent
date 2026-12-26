import requests
import math
import re

# ---------- 1. WEATHER (Open-Meteo, no key) ----------
def get_weather(city: str):
    try:
        # Geocode city to lat/lon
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

        # Get current weather
        weather = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": lat,
                "longitude": lon,
                "current_weather": "true"
            },
            timeout=10
        ).json()

        cw = weather.get("current_weather", {})
        temp = cw.get("temperature")
        wind = cw.get("windspeed")
        return f"Weather in {name}: {temp}°C, wind {wind} km/h."
    except Exception as e:
        return f"Weather error: {e}"


# ---------- 2. CALCULATOR (safe math) ----------
def calculator(expression: str):
    try:
        # Allow only numbers and math operators
        allowed = re.fullmatch(r"[0-9+\-*/(). %^]+", expression.strip())
        if not allowed:
            return "I can only calculate math expressions like 25 * 48."

        expr = expression.replace("^", "**").replace("%", "/100")
        result = eval(expr, {"__builtins__": None, "math": math}, {})
        return f"Result: {result}"
    except Exception:
        return "Could not calculate that expression."


# ---------- 3. CURRENCY (Frankfurter, no key) ----------
def convert_currency(amount: float, from_cur: str, to_cur: str):
    try:
        res = requests.get(
            "https://api.frankfurter.app/latest",
            params={"amount": amount, "from": from_cur.upper(), "to": to_cur.upper()},
            timeout=10
        ).json()
        rates = res.get("rates", {})
        if not rates:
            return f"Could not convert {from_cur} to {to_cur}."
        target = list(rates.keys())[0]
        return f"{amount} {from_cur.upper()} = {rates[target]} {target}"
    except Exception as e:
        return f"Currency error: {e}"


# ---------- 4. DICTIONARY (Free Dictionary API, no key) ----------
def define_word(word: str):
    try:
        res = requests.get(
            f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}",
            timeout=10
        ).json()
        if isinstance(res, list) and res:
            meanings = res[0].get("meanings", [])
            if meanings:
                definition = meanings[0]["definitions"][0]["definition"]
                return f"{word}: {definition}"
        return f"No definition found for '{word}'."
    except Exception as e:
        return f"Dictionary error: {e}"


# ---------- 5. WIKIPEDIA (REST API, no key) ----------
def wikipedia_summary(topic: str):
    try:
        res = requests.get(
            f"https://en.wikipedia.org/api/rest_v1/page/summary/{topic.replace(' ', '_')}",
            timeout=10
        ).json()
        if "extract" in res:
            return res["extract"]
        return f"No Wikipedia article found for '{topic}'."
    except Exception as e:
        return f"Wikipedia error: {e}"


# ---------- 6. COUNTRY INFO (REST Countries, no key) ----------
def country_info(country: str):
    try:
        res = requests.get(
            f"https://restcountries.com/v3.1/name/{country}",
            timeout=10
        ).json()
        if isinstance(res, list) and res:
            c = res[0]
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
        res = requests.get("https://official-joke-api.appspot.com/random_joke", timeout=10).json()
        return f"{res.get('setup')} ... {res.get('punchline')}"
    except Exception as e:
        return f"Joke error: {e}"

def get_advice():
    try:
        res = requests.get("https://api.adviceslip.com/advice", timeout=10).json()
        return res.get("slip", {}).get("advice", "No advice found.")
    except Exception as e:
        return f"Advice error: {e}"

def get_cat_fact():
    try:
        res = requests.get("https://catfact.ninja/fact", timeout=10).json()
        return res.get("fact", "No cat fact found.")
    except Exception as e:
        return f"Cat fact error: {e}"


# ---------- 8. MUSEUM ART (Art Institute of Chicago, no key) ----------
def search_art(query: str):
    try:
        res = requests.get(
            "https://api.artic.edu/api/v1/artworks/search",
            params={"q": query, "limit": 1},
            timeout=10
        ).json()
        data = res.get("data", [])
        if data:
            title = data[0].get("title")
            return f"Art found: {title}"
        return "No artwork found."
    except Exception as e:
        return f"Art error: {e}"
