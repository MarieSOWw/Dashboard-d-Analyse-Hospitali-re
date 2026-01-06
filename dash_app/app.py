# -*- coding: utf-8 -*-
"""
Application Dash pour l'analyse des données hospitalières
========================================================

Ce programme permet de créer un dashboard interactif
afin d'analyser les données hospitalières :
- durée de séjour
- qualité des soins
- coûts d'hospitalisation
"""

# ======================================================================
# IMPORTATION DES BIBLIOTHÈQUES
# ======================================================================

import dash                      # Framework Dash pour créer l'application web
from dash import dcc, html       # Composants graphiques (graphiques, menus, HTML)
import pandas as pd              # Manipulation et analyse des données
import os                        # Gestion des chemins de fichiers

# ======================================================================
# INITIALISATION DE L'APPLICATION DASH
# ======================================================================

# Création de l'application Dash
app = dash.Dash(
    __name__,                                    # Nom du module principal
    title="Analyse Hospitalière",                # Titre de l'application (onglet navigateur)
    suppress_callback_exceptions=True,           # Autorise les layouts dynamiques
    meta_tags=[                                  # Paramètres pour le responsive design
        {"name": "viewport", "content": "width=device-width, initial-scale=1.0"}
    ]
)

# Récupération du serveur Flask 

server = app.server

# ======================================================================
# CHARGEMENT ET PRÉPARATION DES DONNÉES
# ======================================================================

def load_data():
    """
    Fonction qui charge et prépare les données hospitalières.
    
    Returns:
        pd.DataFrame : données prêtes pour l'analyse
    """

    # Récupération du dossier où se trouve ce fichier Python
    script_dir = os.path.dirname(os.path.abspath(__file__))

    # Construction du chemin vers le fichier CSV
    csv_path = os.path.join(script_dir, 'data', 'hospital_data.csv')

    # Vérification de l'existence du fichier
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Fichier introuvable : {csv_path}")

    # Lecture du fichier CSV avec Pandas
    # Le séparateur est ';' et l'encodage est UTF-8
    df = pd.read_csv(csv_path, sep=';', encoding='utf-8')

    # ==================================================================
    # TRAITEMENT DES DATES
    # ==================================================================

    # Conversion des colonnes de dates en format datetime
    df['DateAdmission'] = pd.to_datetime(df['DateAdmission'], format='%d/%m/%Y')
    df['DateSortie'] = pd.to_datetime(df['DateSortie'], format='%d/%m/%Y')

    # Création de nouvelles variables temporelles
    df['Mois'] = df['DateAdmission'].dt.to_period('M').astype(str)   # Mois (YYYY-MM)
    df['Annee'] = df['DateAdmission'].dt.year                        # Année
    df['MoisNom'] = df['DateAdmission'].dt.strftime('%B %Y')         # Mois lisible

    # ==================================================================
    # INDICATEURS ÉCONOMIQUES
    # ==================================================================

    # Calcul du coût par jour d'hospitalisation
    # On évite la division par zéro avec replace(0, pd.NA)
    df['CoutParJour'] = df['Cout'] / df['DureeSejour'].replace(0, pd.NA)

    # ==================================================================
    # CATÉGORISATION DES ÂGES
    # ==================================================================

    # Création de classes d'âge pour faciliter l'analyse
    df['CategorieAge'] = pd.cut(
        df['Age'],
        bins=[0, 18, 35, 50, 65, 120],
        labels=['0-18 ans', '19-35 ans', '36-50 ans', '51-65 ans', '65+ ans']
    )

    # Retourne le DataFrame final
    return df

# Chargement des données au démarrage de l'application
df = load_data()

# ======================================================================
# IMPORT DU LAYOUT ET DES CALLBACKS
# ======================================================================

# Import du layout (structure visuelle de l'application)
from layout import create_layout

# Import des callbacks (interactivité des graphiques)
from callbacks import register_callbacks

# Définition du layout principal de l'application
app.layout = create_layout(app)

# Enregistrement de tous les callbacks avec les données
register_callbacks(app, df)

# ======================================================================
# POINT D'ENTRÉE DE L'APPLICATION
# ======================================================================

if __name__ == '__main__':

    # Affichage d'informations dans la console au démarrage
    print("=" * 70)
    print("🏥 DÉMARRAGE DU DASHBOARD D'ANALYSE HOSPITALIÈRE")
    print("=" * 70)
    print(f"📊 Données chargées : {len(df)} patients")
    print(f"📅 Période : {df['DateAdmission'].min().strftime('%d/%m/%Y')} "
          f"→ {df['DateAdmission'].max().strftime('%d/%m/%Y')}")
    print(f"🏥 Départements : {df['Departement'].nunique()}")
    print(f"🦠 Pathologies : {df['Maladie'].nunique()}")
    print("=" * 70)

    # Lancement de l'application Dash
    app.run(debug=True)
