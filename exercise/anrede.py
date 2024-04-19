"""
    Für eine Nachricht soll von einem Programm automatisch die Anrede
    fomuliert werden. Fogeldne Variablen existieren:

    - name (Name)
    - sex (Geschlecht)
    - current_hour (aktuelle Uhrzeit)

    Die Anrede soll je nach Tageszeit mit "Guten Morgen" (0-9 Uhr),
    "Guten Tag" (10-17 Uhr), "Guten Abend" (18-0 Uhr) beginnen und
    anschliessend mit "Herr xxx" bzw. "Frau xxx" forgesetzt werden.
    Für xxx soll der entsprechende Name eingesetzt werden.
"""


# noinspection PyShadowingNames
def generate_greeting(name, sex, current_hour):
    # Bestimme die Anrede basierend auf der aktuellen Uhrzeit
    if 0 <= current_hour < 10:
        greeting = "Guten Morgen"
    elif 10 <= current_hour < 18:
        greeting = "Guten Tag"
    else:
        greeting = "Guten Abend"

    # Bestimme die Anrede basierend auf dem Geschlecht
    if sex.lower() == "männlich":
        anrede = "Herr"
    elif sex.lower() == "weiblich":
        anrede = "Frau"
    else:
        anrede = ""  # Fallback, wenn Geschlecht nicht angegeben oder nicht erkannt wird

    # Formuliere die vollständige Anrede
    return f"{greeting}, {anrede} {name}"


# Beispieldaten
name = "Max Mustermann"
sex = "männlich"
current_hour = 14

anrede = generate_greeting(name, sex, current_hour)
print(anrede)
