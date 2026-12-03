import html as html_lib

import data_fetcher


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
    search_animal = input("Which animal are you looking for? ").strip()
    animals_data = data_fetcher.fetch_data(search_animal)

    if not animals_data:
        print(f"Für '{search_animal}' wurden keine Tiere gefunden.")
        output = (
            f"<h2>Das Tier „{html_lib.escape(search_animal)}“ existiert nicht.</h2>"
        )
    else:
        for animal in animals_data:
            characteristics = animal.get("characteristics", {})
            locations = animal.get("locations", [])

            print(animal.get("name", "Unknown"))
            print("Lebensraum:", characteristics.get("habitat", "Unbekannt"))
            print("Nahrung:", characteristics.get("diet", "Unbekannt"))
            print("Fundorte:", ", ".join(locations) if locations else "Unbekannt")
            print()

        output = ""
        for animal_obj in animals_data:
            output += serialize_animal(animal_obj)

    with open("animals_template.html", "r", encoding="utf-8") as handle:
        template = handle.read()

    page = template.replace("__REPLACE_ANIMALS_INFO__", output)

    with open("animals.html", "w", encoding="utf-8") as handle:
        handle.write(page)

    print("Die Webseite wurde in animals.html gespeichert.")


if __name__ == "__main__":
    main()