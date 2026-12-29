# Domaine du MVP : préparer un grand jeu et calculer sa rotation (F-01, F-02).

from datetime import timedelta

DUREE_CRENEAU = timedelta(minutes=20)


class ErreurJeu(Exception):
    pass


class Equipe:
    def __init__(self, nom):
        self.nom = nom


class Poste:
    def __init__(self, nom, attente=False):
        self.nom = nom
        self.attente = attente  # True seulement pour le poste d'attente au QG


class Creneau:
    def __init__(self, debut):
        self.debut = debut
        self.fin = debut + DUREE_CRENEAU

    def __str__(self):
        return f"{self.debut:%Hh%M}-{self.fin:%Hh%M}"


class Passage:
    # Une équipe qui se trouve à un poste pendant un créneau
    def __init__(self, equipe, poste, creneau):
        self.equipe = equipe
        self.poste = poste
        self.creneau = creneau


class GrandJeu:
    def __init__(self, nom, debut, fin):
        if fin <= debut:
            raise ErreurJeu("l'heure de fin doit être après l'heure de début.")
        self.nom = nom
        self.debut = debut
        self.fin = fin
        self.equipes = []
        self.postes = []
        self.positions = []  # les postes + le poste d'attente s'il y en a un
        self.creneaux = []
        self.passages = []

    def ajouter_equipe(self, nom):
        nom = self.verifier_nom(nom, self.equipes)
        self.equipes.append(Equipe(nom))

    def ajouter_poste(self, nom):
        nom = self.verifier_nom(nom, self.postes)
        self.postes.append(Poste(nom))

    def verifier_nom(self, nom, deja_la):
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

    def calculer_rotation(self):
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

    def a_une_rotation(self):
        return len(self.passages) > 0

    def passages_de(self, equipe):
        return [p for p in self.passages if p.equipe is equipe]

    def equipe_au_poste(self, poste, creneau):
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
