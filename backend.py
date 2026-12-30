"""Calculs provisoires, pour que la page fonctionne dès maintenant.

Remplacez chaque fonction par celle de votre module en gardant les mêmes
entrées et sorties : app.py n'aura pas à changer.
"""
import csv
import io
import math

import numpy as np
from sklearn.cluster import KMeans  # provisoire : à remplacer par votre K-means

# Nom, centre (x, y) en km et nombre d'élèves. Positions simulées et approximatives.
QUARTIERS = [
    ("Tevragh Zeina", (2.3, 7.2), 45),
    ("Ksar", (4.9, 6.6), 35),
    ("Teyarett", (5.8, 8.7), 30),
    ("Dar Naim", (8.2, 8.0), 30),
    ("Toujounine", (8.4, 5.2), 35),
    ("Sebkha", (2.1, 4.6), 30),
    ("El Mina", (2.6, 2.3), 30),
    ("Arafat", (6.2, 3.4), 45),
    ("Riyad", (4.7, 1.2), 20),
]


class DonneesInvalidesError(Exception):
    """Un fichier ou un réglage ne peut pas être utilisé."""


def donnees_exemple(graine=7):
    """300 élèves fictifs et des points d'arrêt tous les 250 m sur les routes."""
    alea = np.random.default_rng(graine)

    etudiants = []
    for quartier, centre, nombre in QUARTIERS:
        positions = np.clip(alea.normal(centre, 0.45, size=(nombre, 2)), 0.1, 9.9)
        for x, y in positions:
            etudiants.append({"id": len(etudiants) + 1, "quartier": quartier,
                              "x": round(float(x), 3), "y": round(float(y), 3)})

    lieux = []
    pas = [i * 0.25 for i in range(41)]  # de 0 à 10 km
    for numero, axe in enumerate((1.0, 3.1, 5.2, 7.1, 9.0), start=1):
        for t in pas:
            lieux.append({"id": len(lieux) + 1, "route": f"Nord-Sud {numero}", "x": axe, "y": t})
        for t in pas:
            lieux.append({"id": len(lieux) + 1, "route": f"Est-Ouest {numero}", "x": t, "y": axe})
    return etudiants, lieux


def lire_csv(fichier, colonnes):
    """Module 2. Lit un CSV envoyé et signale la première ligne fautive."""
    nom = fichier.name
    try:
        texte = fichier.getvalue().decode("utf-8-sig")
    except UnicodeDecodeError:
        raise DonneesInvalidesError(
            f"{nom} n'est pas lisible. Enregistrez-le au format « CSV UTF-8 »."
        ) from None

    entete = texte.split("\n", 1)[0]
    separateur = ";" if entete.count(";") > entete.count(",") else ","
    lecteur = csv.DictReader(io.StringIO(texte), delimiter=separateur)

    manquantes = [c for c in colonnes if c not in (lecteur.fieldnames or [])]
    if manquantes:
        raise DonneesInvalidesError(f"{nom} : colonne manquante : {', '.join(manquantes)}.")

    lignes, identifiants = [], set()
    for ligne in lecteur:
        numero = lecteur.line_num
        for colonne in colonnes:
            if not (ligne[colonne] or "").strip():
                raise DonneesInvalidesError(f"{nom}, ligne {numero} : « {colonne} » est vide.")
        if ligne["id"] in identifiants:
            raise DonneesInvalidesError(
                f"{nom}, ligne {numero} : l'identifiant {ligne['id']} apparaît deux fois."
            )
        identifiants.add(ligne["id"])
        try:
            ligne["x"] = float(ligne["x"].replace(",", "."))
            ligne["y"] = float(ligne["y"].replace(",", "."))
            if not (math.isfinite(ligne["x"]) and math.isfinite(ligne["y"])):
                raise ValueError
        except ValueError:
            raise DonneesInvalidesError(
                f"{nom}, ligne {numero} : x et y doivent être des nombres (en km)."
            ) from None
        lignes.append(ligne)

    if not lignes:
        raise DonneesInvalidesError(f"{nom} ne contient aucune ligne de données.")
    return lignes


def calculer_arrets(positions, k):
    """Module 1. Reçoit les positions (n, 2) et k.

    Rend les centres (k, 2) et le numéro de groupe (0 à k-1) de chaque élève.
    """
    modele = KMeans(n_clusters=k, n_init=10, random_state=0).fit(positions)
    return modele.cluster_centers_, modele.labels_


def placer_sur_route(centres, points_route):
    """Module 2. Rend, pour chaque centre, l'indice du point de route le plus proche."""
    ecarts = points_route[None, :, :] - centres[:, None, :]
    return (ecarts ** 2).sum(axis=2).argmin(axis=1)
