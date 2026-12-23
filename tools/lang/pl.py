# FOLLOW's Polish songs, for the end of every version's list. There is no Polish version of Rainbow mode yet, so this file
# has only the songs (gen_kid_lang.py songs_of); the words on the screen would go here too.
# Each is taken note for note from the score in the song's article on Polish Wikipedia, and moved, where it says, to fit the
# keys at OCT 0 (F3 .. G5). A score repeats each half; here each half is played once.
FLAG = "PL"                             # where these songs are from, as a flag beside them
SONG_PICS = {
    'WLAZŁ KOTEK': 'KITTY',
    'LULAJŻE JEZUNIU': 'OWL',
    'PRZYBIEŻELI DO BETLEJEM': 'SHEEP',
    'DZISIAJ W BETLEJEM': 'STAR',
}

SOLFA_SONGS = []
SONGS = [
    # Wlazł kotek na płotek, "a kitten climbed the fence" (a folk song from the 1700s; its score is in ABC notation)
    ("WLAZŁ KOTEK", "G4 E4 E4 F4 D4 D4 C4 E4 G4 G4 E4 E4 F4 D4 D4 C4 E4 C4", "3/4"),
    # Lulajże, Jezuniu (a lullaby carol, probably from the later 1600s; moved -5)
    ("LULAJŻE JEZUNIU", "E4 E4 E4 F4 F4 E4 D4 D4 D4 F4 E4 C4 C4 C4 D4 D4 C4 B3 A3 B3 D4 C4 G4 G4 G4 A4 A4 G4 F4 F4 A4 A4 G4 E4 E4 E4 F4 F4 E4 D4 G4 F4 F4 E4", "3/4"),
    # Przybieżeli do Betlejem (a carol from the 1600s; moved -3)
    ("PRZYBIEŻELI DO BETLEJEM", "C4 B3 C4 D4 E4 D4 E4 F4 G4 A4 G4 C5 G4 G4 A4 G4 F4 E4 F4 F4 F4 G4 F4 E4 D4 E4 F4 G4 E4 D4 C4", "2/4"),
    # Dzisiaj w Betlejem (a carol, nobody knows by whom; its words were in a songbook of 1878)
    ("DZISIAJ W BETLEJEM", "G4 G4 D4 G4 A4 B4 B4 A4 B4 C5 D5 E5 D5 C5 B4 A4 D5 D5 C5 B4 A4 G4 G4 D4 G4 B4 D5 D5 C5 B4 A4 G4 G4 D4 G4 B4 C5 E5 D5 C5 B4 C5 C5 E5 D5 C5 B4 C5 D5 D5 E5 D5 C5 B4 A4 G4", "3/4"),
]
