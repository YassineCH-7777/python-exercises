ch = """Chaque matin !, Léa quitte son appartement avant huit heures pour rejoindre son travail à pied.
Elle aime observer les rues qui s'animent peu à peu, les boulangeries qui ouvrent leurs portes et les premiers rayons du soleil.

Ce court trajet lui permet de respirer l'air frais et de préparer calmement sa journée avant d'arriver au bureau."""

elimined = [",", ";", "?", "!", ".", ":"]

nbr_phrases= 0
mots = []
nbr_mots= 0
occurrences = {}

paragraphes= ch.strip().split("\n\n")
for p in paragraphes:
    phrases = p.split(".")
    for phrase in phrases:
        if phrase.strip():
            nbr_phrases += 1
    
    for signe in elimined:
        p = p.replace(signe, "")
    for mot in p.split():
        mots.append(mot)
        nbr_mots += 1
        occurrences[mot] = occurrences.get(mot, 0) + 1


x = {
    "nbr_phrases":nbr_phrases,
    "nbr_mots":nbr_mots,
    "occurrences": occurrences
}

print(x)