## Spécifications PRE/POST

# 1. Méthode verifier_nom():

# 1.A. Signature : "def verifier_nom(self, nom, deja_la)" - > str.
                 Types : "nom" -> "str", "deja_la" -> "list " (d'equipe ou de poste).

# 1.B. Code : def verifier_nom(self, nom, deja_la):
        """ Cette méthode sert à vérifier que le "nom" encodé respecte bien les consignes d'encodage.
        PRE : La méthode reçoit un paramètre "nom" qui est une chaine (str). 
            Le paramètre "deja_la" contient la liste des postes ou équipes qui seraient déjà présentes, il est de type str (liste d'objets).
        POST : Le renvoie de la méthode sera "nom", il ne pourra pas être vide et ne pourra pas déjà être présent dans la liste d'objet "deja_la". 
            "Deja_la" lui ne sera pas modifié durant l'appel de cette méthode mais juste parcouru. 
        Exceptions : Deux cas peuvent soulever une ErreurJeu, soit si la chaine est vide, soit si "nom" est présent dans la liste "deja_la".
        """
        nom = nom.strip()
        if nom == "":
            raise ErreurJeu("le nom ne peut pas être vide.")
        for element in deja_la:
            if element.nom.lower() == nom.lower():
                raise ErreurJeu(f"« {nom} » existe déjà.")
        return nom

# 1.C. Tableau des valeurs d'entrées/sorties ([Chiens] => indique une liste contenant l'équipe "Chiens") :

| nom | deja_la | Sortie prévue |
|---|---|---|
| "Chiens" | [Chiens] | "Chiens" |
| "  Chien  " | [Chiens] | "Chiens" (espaces retirés) |
| "Chiens des neiges" | [Chiens] | "Chiens des neiges" |
| "Chiens" | [] | "Chiens" |
| "chiens" | [Chiens] | ErreurJeu : « chiens » existe déjà. |
| " CHIENS " | [Chiens] | ErreurJeu : « CHIENS » existe déjà. |
| "" | [Chiens] | ErreurJeu : le nom ne peut pas être vide. |
| "   " | [] | ErreurJeu : le nom ne peut pas être vide. |  



# 2. Méthode calculer_rotation():

# 2.A. Signature : "def calculer_rotation(self)" -> "None" 

# 2.B. Code : def calculer_rotation(self):
        # Rotation en décalage : au créneau t, l'équipe i va à la position
        # (i + t) % nombre de positions. Deux équipes ne sont donc jamais
        # au même poste en même temps, et personne ne refait un poste.
        """ Cette méthode permet de calculer l'ensemble de la rotation en prenant comptent des équipes, des postes encodés et des créneaux disponibles.
        PRE : On va retrouver dans la méthode plusieurs données rentrées, 
        les noms des équipes et postes sont des listes respectives (liste d'équipes et liste des postes).
        La durée du jeu est déterminée par self.debut et self.fin et on aura DUREE_CRENEAU qui déterminera la durée d'un créneau.     
        POST : Cette méthode renverra la rotation calculé des postes et des équipes.
        Si le nombre de poste est insuffisant, un poste d'attente sera rajouté au QG.
        On crée les créneaux disponibles sans dépasser l'heure de fin.
        On crée les passages de chaque équipe à chaque créneau.
        Les attributs position, creneaux et passages sont mis à jour.
        Exceptions : Cette méthode va lever "ErreurJeu" dans plusieurs cas. 
        Si aucune équipe ou aucun poste n'a été rajouté.
        Si le nombre d'équipes dépasse le nombre de postes de plus d'une équipe.
        Si la durée du jeu est trop courte et qu'on ne peut pas créer de créneau.
        Quand une erreur est levée, aucun attribut n'est alors modifié.
        """
        nb_equipes = len(self.equipes)
        nb_postes = len(self.postes)
        if nb_equipes == 0 or nb_postes == 0:
            raise ErreurJeu("il faut au moins une équipe et un poste.")
        if nb_equipes > nb_postes + 1:
            raise ErreurJeu(f"{nb_equipes} équipes pour {nb_postes} postes, c'est trop. "
                            "Il faut au maximum une équipe de plus que de postes.")

        positions = list(self.postes)
        if nb_equipes > nb_postes:
            positions.append(Poste("Attente (QG)", attente=True))

        # Un créneau par position au maximum, sans dépasser l'heure de fin
        creneaux = []
        debut = self.debut
        while len(creneaux) < len(positions) and debut + DUREE_CRENEAU <= self.fin:
            creneaux.append(Creneau(debut))
            debut = debut + DUREE_CRENEAU
        if len(creneaux) == 0:
            raise ErreurJeu("le jeu est trop court pour un créneau de 20 minutes.")

        passages = []
        for t in range(len(creneaux)):
            for i in range(nb_equipes):
                poste = positions[(i + t) % len(positions)]
                passages.append(Passage(self.equipes[i], poste, creneaux[t]))

        self.positions = positions
        self.creneaux = creneaux
        self.passages = passages

# 2.C. Tableau des valeurs d'entrées/sorties : 

| Équipes / postes / heures | Sortie prévue |
|---|---|
| Jeu d’exemple : 7 / 6, de 14h00 à 17h30 | positions : les 6 postes puis « Attente (QG) » ; 7 créneaux, de 14h00-14h20 à 16h00-16h20 ; 49 passages ; à 14h00, Loups est à Corde et Lynx au poste d’attente |
| 6 / 6, de 14h00 à 16h00 | 6 créneaux, 36 passages, pas de poste d’attente |
| 10 / 10, de 14h00 à 17h30 | 10 créneaux, le dernier de 17h00 à 17h20 |
| 2 / 4, de 14h00 à 17h00 | 4 créneaux, 8 passages : 2 postes libres à chaque créneau |
| 7 / 6, de 14h00 à 15h00 | 3 créneaux seulement, 21 passages |
| 0 équipe, 3 postes | ErreurJeu : il faut au moins une équipe et un poste. |
| 3 équipes, 0 poste | ErreurJeu : il faut au moins une équipe et un poste. |
| 8 / 6 | ErreurJeu : 8 équipes pour 6 postes, c'est trop. Il faut au maximum une équipe de plus que de postes. |
| 2 / 2, de 14h00 à 14h10 | ErreurJeu : le jeu est trop court pour un créneau de 20 minutes. |
| Jeu d’exemple, rotation calculée deux fois de suite | Toujours 49 passages, 6 postes et 7 positions : rien n’est dupliqué |
| 8 / 6, calcul refusé (cas 8) | positions, creneaux et passages restent vides |

# 3. Méthode equipe_eu_poste():

# 3.A. Signature : "def equipe_au_poste(self, poste, creneau)" -> "None" ou "Equipe"
                Types : "poste" -> "Poste", "creneau" -> "Creneau"

# 3.B. Code : def equipe_au_poste(self, poste, creneau):
        """ Cette méthode a pour but de savoir quel équipe se trouve au post demandé, à un créneau donné.
            PRE : On reçoit en paramètre "poste" qui est un objet de type Poste et qui nous indique quel poste nous voulons vérifier. 
            On reçoit aussi "creneau" qui est un objet de type Creneau.
            POST : On aura comme retour l'équipe se trouvant au "poste" demandé pendant le "creneau" demandé. 
            Si aucune des équipe se trouve au poste, ça renvoie "None".
            Aucun attribut sera modifié avec cette méthode.
            Exceptions : Aucune excpetion particulière est levée.
            """
        for p in self.passages:
            if p.poste is poste and p.creneau is creneau:
                return p.equipe
        return None  # personne à ce poste pendant ce créneau

# 3.C. Tableau des valeurs d'entrées/sorties (jeu d'exemple): 

| poste | creneau | Sortie prévue |
|---|---|---|
| Corde | 14h00-14h20 | Loups |
| Corde | 14h20-14h40 | Lynx |
| Attente (QG) | 14h00-14h20 | Lynx |
| Trésor | 16h00-16h20 | Lynx |
| P3 d’un jeu à 2 équipes et 4 postes | 14h00-14h20 | None (poste libre) |
| Un nouvel objet Poste("Corde"), qui n’est pas celui du jeu | 14h00-14h20 | None (comparaison par identité) |
| Un poste d’un jeu dont la rotation n’est pas calculée | Creneau(14h00) | None |