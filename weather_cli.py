"""
Pixel Weather CLI - Terminal weather dashboard with ASCII art
"""
import json
import urllib.request

ICONS = {
    "sunny": "  \\  /  \n _ /\"\"\\_ \n  \\__/ \n  /  \\  ",
    "cloudy": "    .--.\n  .(    ).\n (_.._..) ",
    "rainy":  "    .--.\n  .(    ).\n (_.._..) \n  ' ' ' '",
    "default":"  ???  "
}

def get_weather(city: str) -> dict:
    url = f"https://wttr.in/{city}?format=j1"
    try:
        with urllib.request.urlopen(url, timeout=5) as r:
            return json.loads(r.read())
    except Exception:
        return {}

def display(city: str):
    print(f"\n🌍 Weather for {city}\n{'='*30}")
    data = get_weather(city)
    if not data:
        print("Could not fetch weather. Check your internet connection.")
        return
    current = data["current_condition"][0]
    desc = current["weatherDesc"][0]["value"].lower()
    temp_c = current["temp_C"]
    feels = current["FeelsLikeC"]
    humidity = current["humidity"]
    icon_key = next((k for k in ICONS if k in desc), "default")
    print(ICONS[icon_key])
    print(f"\n  Condition : {desc.title()}")
    print(f"  Temp      : {temp_c}°C (Feels like {feels}°C)")
    print(f"  Humidity  : {humidity}%")
    print()

if __name__ == "__main__":
    import sys
    city = sys.argv[1] if len(sys.argv) > 1 else "London"
    display(city)
