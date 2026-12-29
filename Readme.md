# Présentation

Titre : Grands Jeux scouts pour la compagnie des Hérons.
But : Il permet de facilité la création d'un jeu scout avec un système de tournante entre des équipes et des postes et le respect d'un horaire précis.

# Lancement du programme

python tui.py

On peut configurer nous même le jeu en entier avec des postes, équipes ou encore contraintes horaire. Mais un version préenregistrée est aussi présente avec des postes et des équipes déjà prédéfinies pour gagner du temps.

# Lancement des tests

python -m unittesst -v

# Organisation des fichiers

Le fichier "domaine.py" : On retrouve dans ce fichier tout le code reprennant les données, règles du jeu et fonction nécessaire au fonctionnement du code.

Le fichier "tui.py" : Ce fichier-ci se concentre plus sur la partie affichage (en terminal) du jeu.

Les fichiers tests : Ces fichiers reprennent uniquement les codes nécessaires à la réalisation des tests.

Dans le dossier docs : On y retrouve mes spécifications, cas-utilisation, séquence et analyse-ia.

# Origine du code et usage IA

Le MVP vient du projet de groupe (réalisé en grande majorité par moi), tout ce qui suit le premier commit est fait seul. L'IA m'a juste servi à préparer le plan de travail et à m'expliquer certaines notions, tout est documenté dans "docs/analyse-ia.md".

