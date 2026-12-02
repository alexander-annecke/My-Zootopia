import os
import requests


API_KEY = os.getenv("API_NINJAS_KEY")

def load_data():
    """Ruft die Tierinformationen für Fox von der API ab."""
    if not API_KEY:
        raise ValueError("Der API-Key fehlt. Setze die Umgebungsvariable API_NINJAS_KEY.")

    from requests.adapters import HTTPAdapter
    from urllib3.util.retry import Retry

    session = requests.Session()
    retries = Retry(
        total=3,
        connect=3,
        backoff_factor=1,
        allowed_methods=["GET"],
    )
    session.mount("https://", HTTPAdapter(max_retries=retries))

    response = session.get(
        "https://api.api-ninjas.com/v1/animals",
        headers={"X-Api-Key": API_KEY},
        params={"name": "Fox"},
        timeout=15,
    )
    response.raise_for_status()
    return response.json()
    response.raise_for_status()
    return response.json()


def serialize_animal(animal_obj):
    """Erstellt das HTML für ein einzelnes Tier."""
    characteristics = animal_obj.get("characteristics", {})
    taxonomy = animal_obj.get("taxonomy", {})
    locations = animal_obj.get("locations", [])

    location_text = " and ".join(locations) if locations else "Unknown"
    animal_type = characteristics.get("type") or taxonomy.get("class", "Unknown")

    return (
        '<li class="cards__item">\n'
        f'  <div class="card__title">{animal_obj.get("name", "Unknown")}</div>\n'
        '  <p class="card__text">\n'
        f'    <strong>Diet:</strong> {characteristics.get("diet", "Unknown")}<br/>\n'
        f'    <strong>Location:</strong> {location_text}<br/>\n'
        f'    <strong>Type:</strong> {animal_type}<br/>\n'
        '  </p>\n'
        '</li>\n'
    )


def main():
    animals_data = load_data()

    output = ""
    for animal_obj in animals_data:
        output += serialize_animal(animal_obj)

    with open("animals_template.html", "r", encoding="utf-8") as handle:
        template = handle.read()

    html = template.replace("__REPLACE_ANIMALS_INFO__", output)

    with open("animals.html", "w", encoding="utf-8") as handle:
        handle.write(html)


if __name__ == "__main__":
    main()


animals_data = load_data()

for animal in animals_data:
    print(animal["name"])
    print("Lebensraum:", animal["characteristics"].get("habitat", "Unbekannt"))
    print("Nahrung:", animal["characteristics"].get("diet", "Unbekannt"))
    print("Fundorte:", ", ".join(animal.get("locations", [])))
    print()