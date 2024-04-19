# Damit wir uns nicht wiederholen und sich dirch die Wiederholung keine
# Fehler einschleichen definieren wir an dieser Stelle entsprechende konstante
# Werte für die einzelnen 'Keys' unseres 'Dictionaries'.

FILE = 'file'
NEW = 'new'
OPEN = 'open'
SAVE = 'save'
SAVE_AS = 'save as'

menu = {
    'en': {
        FILE: {
            NEW: 'New',
            OPEN: 'Open',
            SAVE: 'Save',
            SAVE_AS: 'Save as'
        }
    },
    'de': {
        FILE: {
            NEW: 'Neu',
            OPEN: 'Öffnen',
            SAVE: 'Speichern',
            SAVE_AS: 'Speichern unter'
        }
    },
    'fr': {
        FILE: {
            NEW: 'Neu',
            OPEN: 'Öffnen',
            SAVE: 'Speichern',
            SAVE_AS: 'Speichern unter'
        }
    }
}

sprache = input("Bitte Sprache eingeben (en/de): ")
# Plausibilisierung


print(menu[sprache][FILE][SAVE_AS])
