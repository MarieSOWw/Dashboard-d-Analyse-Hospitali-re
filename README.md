# 🏥 Dashboard d'Analyse Hospitalière


## 📋 Table des Matières
- [Présentation](#-présentation)
- [Problématique](#-problématique)
- [Fonctionnalités](#-fonctionnalités)
- [Architecture](#-architecture)
- [Prérequis](#-prérequis)
- [Installation](#-installation)
- [Structure du Projet](#-structure-du-projet)
- [Utilisation](#-utilisation)
- [Visualisations](#-visualisations)
- [Données](#-données)
- [Déploiement](#-déploiement)
- [Technologies](#-technologies)
- [Contributeur](#-contributeur)

---

## 🎯 Présentation

Dashboard interactif développé avec Dash et Plotly pour analyser les données hospitalières et optimiser la prise en charge des patients. 
L'application permet d'explorer 500 dossiers patients sur une période de 12 mois (décembre 2024 - décembre 2025) à travers 11 visualisations interactives organisées en 4 onglets thématiques.

### Chiffres Clés
- **500 patients** analysés
- **7 pathologies** suivies
- **7 départements** hospitaliers
- **6 types de traitements**
- **Durée moyenne** : 8 jours
- **Coût moyen** : 4 060 €
- **Corrélation durée-coût** : 0.906 (très forte)

---

## 🎯 Problématique

**Comment améliorer la prise en charge des patients à l'hôpital en conciliant qualité des soins, durée d'hospitalisation et maîtrise des coûts, en tenant compte du profil des patients et des pathologies prises en charge ?**

Ce dashboard répond à cette problématique en fournissant :
- Une **vision macro** de l'activité hospitalière
- Une **analyse granulaire** par pathologie, département et profil patient
- Des **indicateurs financiers** pour identifier les postes de coûts
- Des **insights exploitables** pour optimiser les ressources

---

## ✨ Fonctionnalités

### 🔍 Filtrage Dynamique
- Filtres multi-critères : département, pathologie, traitement, âge
- Mise à jour en temps réel de toutes les visualisations
- Bouton de réinitialisation pour revenir à la vue complète

### 📊 Visualisations Interactives (11 graphiques)
1. **Évolution temporelle** : Tendance mensuelle des admissions
2. **Répartition départements** : Distribution par service (pie chart)
3. **Distribution pathologies** : Fréquence des maladies (bar chart horizontal)
4. **Types de traitements** : Approches thérapeutiques (pie chart)
5. **Coûts par pathologie** : Analyse financière comparative
6. **Durée de séjour** : Variabilité par pathologie (box plot)
7. **Profil démographique** : Distribution âge × sexe (grouped bar)
8. **Histogramme âges** : Distribution continue de l'âge
9. **Corrélation durée-coût** : Scatter plot avec régression
10. **Coût journalier** : Par tranche d'âge (box plot)
11. **Heatmap département × pathologie** : Matrice des coûts moyens

### 💡 Interprétations Contextuelles
Chaque graphique est accompagné d'une **boîte d'interprétation** fournissant :
- Les insights clés
- Les chiffres marquants
- Des recommandations actionnables

### 🎨 Interface Moderne
- Design responsive et épuré
- Navigation par onglets thématiques
- Tooltips informatifs sur survol
- Palette de couleurs cohérente

---

## 🏗️ Architecture

L'application suit une architecture modulaire en 3 couches :

```
┌─────────────────────────────────────┐
│         app.py (Main)               │
│  - Initialisation Dash              │
│  - Chargement des données           │
│  - Configuration serveur            │
└─────────────┬───────────────────────┘
              │
    ┌─────────┴─────────┐
    │                   │
┌───▼────────┐  ┌──────▼─────────┐
│ layout.py  │  │  callbacks.py  │
│ - Header   │  │  - 14 callbacks│
│ - Filters  │  │  - Interactivité
│ - 4 Tabs   │  │  - Update logic│
│ - Footer   │  └────────────────┘
└────────────┘
```

### Séparation des Responsabilités
- **`app.py`** : Point d'entrée, configuration, chargement des données
- **`layout.py`** : Structure visuelle, organisation des composants
- **`callbacks.py`** : Logique métier, filtrage, génération des graphiques

---

## 📦 Prérequis

### Logiciels Requis
- **Python** 3.8 ou supérieur
- **pip** (gestionnaire de paquets Python)
- **Git** (optionnel, pour cloner le dépôt)

### Système d'Exploitation
- ✅ Windows 10/11
- ✅ macOS 10.14+
- ✅ Linux (Ubuntu 20.04+, Debian 10+)

### Ressources Matérielles Minimales
- **RAM** : 2 Go minimum (4 Go recommandé)
- **Espace disque** : 500 Mo


---

## 🚀 Installation

### Étape 1 : Cloner le Dépôt

```bash
# Via HTTPS
git clone https://github.com/votre-username/hospital-dashboard.git

# Via SSH
git clone git@github.com:votre-username/hospital-dashboard.git

# Entrer dans le répertoire
cd hospital-dashboard
```

### Étape 2 : Créer un Environnement Virtuel (Recommandé)

#### Windows
```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

### Étape 3 : Installer les Dépendances

```bash
pip install -r requirements.txt
```

**Liste des packages installés :**
- `dash` : Framework web
- `dash-core-components` : Composants graphiques
- `dash-html-components` : Composants HTML
- `plotly` : Bibliothèque de visualisation
- `pandas` : Manipulation de données
- `numpy` : Calculs numériques
- `Flask` : Serveur web (backend Dash)
- `Werkzeug` : Utilitaires WSGI

### Étape 4 : Vérifier la Structure des Fichiers

Assurez-vous que votre structure de fichiers ressemble à ceci :

```
hospital-dashboard/
│
├── app.py                    # Point d'entrée principal
├── layout.py                 # Interface utilisateur
├── callbacks.py              # Logique interactive
├── requirements.txt          # Dépendances Python
├── README.md                 # Documentation (ce fichier)
│
└── data/
    └── hospital_data.csv     # Données hospitalières (500 patients)
```

⚠️ **Important** : Le fichier `hospital_data.csv` doit impérativement se trouver dans le dossier `data/` à la racine du projet.

---

## 📁 Structure du Projet

```
hospital-dashboard/
│
├── 📄 app.py                 # Application principale Dash
│   ├── Initialisation Dash
│   ├── Configuration serveur Flask
│   ├── Fonction load_data()
│   ├── Prétraitement des données
│   └── Point d'entrée __main__
│
├── 📄 layout.py              # Composants visuels
│   ├── create_header()       → En-tête avec titre et statistiques
│   ├── create_filters()      → Filtres multi-critères
│   ├── create_charts_with_tabs()
│   │   ├── Tab 1: Vue d'Ensemble (2 graphiques)
│   │   ├── Tab 2: Pathologies & Traitements (3 graphiques)
│   │   ├── Tab 3: Analyse Financière (4 graphiques)
│   │   └── Tab 4: Profil des Patients (2 graphiques)
│   ├── create_interpretation_box() → Boîtes d'insights
│   └── create_footer()       → Pied de page
│
├── 📄 callbacks.py           # Logique interactive (14 callbacks)
│   ├── init_filter_options() → Initialisation des dropdowns
│   ├── reset_filters()       → Réinitialisation
│   ├── filter_data()         → Filtrage des données
│   ├── update_evolution_graph() → Graphique 1
│   ├── update_departement_graph() → Graphique 2
│   ├── update_pathologies_graph() → Graphique 3
│   ├── update_traitements_graph() → Graphique 4
│   ├── update_cout_pathologie_graph() → Graphique 5
│   ├── update_duree_pathologie_graph() → Graphique 6
│   ├── update_age_sexe_graph() → Graphique 7
│   ├── update_age_distribution_graph() → Graphique 8
│   ├── update_duree_cout_graph() → Graphique 9
│   ├── update_cout_age_graph() → Graphique 10
│   └── update_heatmap() → Graphique 11
│
├── 📄 requirements.txt       # Dépendances Python
│
├── 📄 README.md              # Documentation complète
│
└── 📁 data/
    └── 📊 hospital_data.csv  # Dataset (500 lignes × 10 colonnes)
```

---

## 💻 Utilisation

### Lancement de l'Application

#### Mode Développement (avec debug)
```bash
python app.py
```

L'application sera accessible à l'adresse : **http://127.0.0.1:8050/**

#### Mode Production (sans debug)
Modifiez la dernière ligne de `app.py` :
```python
app.run(debug=False)
```

### Navigation dans le Dashboard

1. **Accès** : Ouvrez votre navigateur à l'adresse affichée dans le terminal
2. **Filtrage** : Utilisez les dropdowns en haut de page pour filtrer les données
3. **Exploration** : Naviguez entre les 4 onglets pour explorer différentes analyses
4. **Interaction** : Survolez les graphiques pour voir les détails (tooltips)
5. **Réinitialisation** : Cliquez sur "🔄 Réinitialiser" pour supprimer tous les filtres

### Filtres Disponibles

| Filtre | Type | Description |
|--------|------|-------------|
| **Département** | Multi-sélection | Oncologie, Cardiologie, Neurologie, Orthopédie, Gériatrie, Pneumologie, Dermatologie |
| **Pathologie** | Multi-sélection | Eczéma, Fracture, Cancer, Infarctus, Alzheimer, Pneumonie, Hypertension |
| **Traitement** | Multi-sélection | Soins Spéciaux, Physiothérapie, Antibiotiques, Radiothérapie, Médication, Chirurgie |
| **Âge** | Multi-sélection | 0-18 ans, 19-35 ans, 36-50 ans, 51-65 ans, 65+ ans |

### Exemple d'Analyse

**Cas d'usage** : Identifier les départements avec les coûts les plus élevés pour les patients âgés

1. Filtre Âge → Sélectionner "65+ ans"
2. Naviguer vers l'onglet "💰 Analyse Financière"
3. Observer le graphique "Heatmap département × pathologie"
4. Lire l'interprétation sous le graphique
5. Identifier les combinaisons département-pathologie les plus coûteuses

---

## 📊 Visualisations

### Onglet 1 : Vue d'Ensemble

#### 1. Évolution Mensuelle des Admissions
- **Type** : Line chart avec markers
- **Insight** : Pic en juillet 2025 (49 patients)
- **Usage** : Planification des ressources selon la saisonnalité

#### 2. Répartition par Département
- **Type** : Donut chart
- **Insight** : Oncologie = 18% des patients
- **Usage** : Allocation budgétaire par service

### Onglet 2 : Pathologies & Traitements

#### 3. Distribution des Pathologies
- **Type** : Bar chart horizontal
- **Insight** : Eczéma le plus fréquent (89 cas)
- **Usage** : Priorisation des protocoles de soins

#### 4. Types de Traitements
- **Type** : Pie chart
- **Insight** : Diversité thérapeutique (6 approches)
- **Usage** : Évaluation du mix thérapeutique

#### 5. Durée de Séjour par Pathologie
- **Type** : Box plot
- **Insight** : Alzheimer = durée la plus longue (8.4j)
- **Usage** : Benchmark des durées d'hospitalisation

### Onglet 3 : Analyse Financière

#### 6. Coût Moyen par Pathologie
- **Type** : Bar chart horizontal
- **Insight** : Alzheimer = pathologie la plus coûteuse (4321 €)
- **Usage** : Identification des postes de coûts majeurs

#### 7. Corrélation Durée-Coût
- **Type** : Scatter plot avec trendline
- **Insight** : Corrélation r=0.906 (très forte)
- **Usage** : Modélisation prédictive des coûts

#### 8. Coût Journalier par Âge
- **Type** : Box plot
- **Insight** : 51-65 ans = coût/jour le plus élevé (514 €)
- **Usage** : Tarification différenciée

#### 9. Heatmap Département × Pathologie
- **Type** : Matrice thermique
- **Insight** : Infarctus en Pneumologie = 5216 € (le plus coûteux)
- **Usage** : Optimisation des parcours de soins

### Onglet 4 : Profil des Patients

#### 10. Profil Démographique
- **Type** : Grouped bar chart
- **Insight** : 27% des patients ont 65+ ans
- **Usage** : Adaptation des ressources gériatriques

#### 11. Distribution des Âges
- **Type** : Histogramme
- **Insight** : Distribution bimodale (2 pics)
- **Usage** : Segmentation de la patientèle

---

## 🗂️ Données

### Format du Fichier CSV

**Emplacement** : `data/hospital_data.csv`  
**Séparateur** : `;` (point-virgule)  
**Encodage** : UTF-8  
**Nombre de lignes** : 500 (+ 1 ligne d'en-tête)  
**Nombre de colonnes** : 10

### Structure des Données

| Colonne | Type | Description | Exemple |
|---------|------|-------------|---------|
| `PatientID` | Integer | Identifiant unique du patient | 1, 2, 3... |
| `Age` | Integer | Âge du patient (1-90 ans) | 25, 67, 42 |
| `Sexe` | String | Sexe du patient (M/F) | M, F |
| `DateAdmission` | Date | Date d'admission (JJ/MM/AAAA) | 15/03/2025 |
| `DateSortie` | Date | Date de sortie (JJ/MM/AAAA) | 22/03/2025 |
| `DureeSejour` | Integer | Durée du séjour en jours | 7, 12, 3 |
| `Maladie` | String | Pathologie diagnostiquée | Cancer, Fracture |
| `Departement` | String | Service hospitalier | Oncologie, Orthopédie |
| `Traitement` | String | Type de traitement appliqué | Chirurgie, Médication |
| `Cout` | Float | Coût total de l'hospitalisation (€) | 3500.0, 5200.0 |

### Colonnes Calculées (dans `app.py`)

| Colonne | Type | Formule | Description |
|---------|------|---------|-------------|
| `Mois` | String | `DateAdmission.to_period('M')` | Format AAAA-MM |
| `Annee` | Integer | `DateAdmission.year` | Année d'admission |
| `MoisNom` | String | `DateAdmission.strftime('%B %Y')` | Nom du mois lisible |
| `CoutParJour` | Float | `Cout / DureeSejour` | Coût quotidien (€/jour) |
| `CategorieAge` | String | `pd.cut()` | Classe d'âge (5 catégories) |

### Valeurs Uniques

```python
Départements (7) : Oncologie, Cardiologie, Neurologie, Orthopédie, 
                   Gériatrie, Pneumologie, Dermatologie

Pathologies (7)  : Eczéma, Fracture, Cancer, Infarctus, Alzheimer, 
                   Pneumonie, Hypertension

Traitements (6)  : Soins Spéciaux, Physiothérapie, Antibiotiques, 
                   Radiothérapie, Médication, Chirurgie

Catégories Âge (5) : 0-18 ans, 19-35 ans, 36-50 ans, 51-65 ans, 65+ ans
```

### Exemple de Lignes

```csv
PatientID;Age;Sexe;DateAdmission;DateSortie;DureeSejour;Maladie;Departement;Traitement;Cout
1;45;M;01/12/2024;08/12/2024;7;Cancer;Oncologie;Radiothérapie;3850.0
2;72;F;03/12/2024;15/12/2024;12;Alzheimer;Gériatrie;Soins Spéciaux;5200.0
3;28;M;05/12/2024;08/12/2024;3;Fracture;Orthopédie;Chirurgie;2100.0
```

---

## 🚀 Déploiement

### Option 1 : Déploiement Local (Intranet)

```bash
# Lancer en mode production sur port 80 (nécessite sudo/admin)
python app.py
# Modifier dans app.py : app.run(host='0.0.0.0', port=80, debug=False)
```

**Accès** : http://[IP-DU-SERVEUR]:80

### Option 2 : Déploiement sur Heroku

```bash
# 1. Créer un fichier Procfile
echo "web: gunicorn app:server" > Procfile

# 2. Créer un runtime.txt
echo "python-3.9.16" > runtime.txt

# 3. Initialiser Git (si pas déjà fait)
git init
git add .
git commit -m "Initial commit"

# 4. Créer l'application Heroku
heroku create nom-de-votre-app

# 5. Déployer
git push heroku main

# 6. Ouvrir l'application
heroku open
```

### Option 3 : Déploiement sur Render

1. Connectez votre dépôt GitHub à Render
2. Configurez le service :
   - **Type** : Web Service
   - **Build Command** : `pip install -r requirements.txt`
   - **Start Command** : `gunicorn app:server`
3. Déployez

### Option 4 : Docker

```dockerfile
# Créer un Dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8050
CMD ["python", "app.py"]
```

```bash
# Build et run
docker build -t hospital-dashboard .
docker run -p 8050:8050 hospital-dashboard
```

---

## 🛠️ Technologies

### Frontend
- **Dash** 2.0+ : Framework web Python pour applications analytiques
- **Plotly** 5.0+ : Bibliothèque de visualisation interactive
- **HTML/CSS** : Structure et style personnalisés

### Backend
- **Python** 3.8+ : Langage de programmation
- **Flask** : Serveur web (intégré dans Dash)
- **Pandas** : Manipulation et analyse de données
- **NumPy** : Calculs numériques et statistiques

### Déploiement
- **Gunicorn** : Serveur WSGI pour production
- **Werkzeug** : Utilitaires WSGI

---

## 📈 Performances

### Temps de Chargement
- **Initialisation** : ~2-3 secondes
- **Filtrage** : < 0.5 seconde
- **Génération graphique** : < 1 seconde

### Optimisations Implémentées
- ✅ Mise en cache des données filtrées (`dcc.Store`)
- ✅ Callbacks optimisés avec `prevent_initial_call`
- ✅ Chargement paresseux des graphiques
- ✅ Compression des données JSON

---

## 🔒 Sécurité

### Bonnes Pratiques Implémentées
- ✅ Pas de données sensibles hardcodées
- ✅ Validation des entrées utilisateur
- ✅ Protection CSRF (intégrée dans Dash)
- ✅ Headers de sécurité HTTP

### Recommandations pour la Production
- [ ] Activer HTTPS (certificat SSL/TLS)
- [ ] Implémenter un système d'authentification
- [ ] Limiter les requêtes (rate limiting)
- [ ] Logger les accès et erreurs

---

## 🐛 Dépannage

### Problème : L'application ne démarre pas

**Erreur** : `FileNotFoundError: Fichier introuvable : data/hospital_data.csv`

**Solution** :
```bash
# Vérifier la structure des dossiers
ls -la data/

# Le fichier CSV doit être présent dans data/
# Si absent, placer hospital_data.csv dans le dossier data/
```

### Problème : Erreur lors de l'installation des dépendances

**Erreur** : `ERROR: Could not find a version that satisfies the requirement...`

**Solution** :
```bash
# Mettre à jour pip
pip install --upgrade pip

# Réinstaller les dépendances
pip install -r requirements.txt --no-cache-dir
```

### Problème : Le dashboard ne se met pas à jour

**Solution** :
```bash
# Vider le cache du navigateur (Ctrl+Shift+R)
# Ou forcer le rechargement avec debug=True dans app.py
```

### Problème : Graphiques vides après filtrage

**Cause** : Aucune donnée ne correspond aux filtres sélectionnés

**Solution** : Cliquer sur "🔄 Réinitialiser" et réessayer avec des critères moins restrictifs

---

## 📚 Documentation Complémentaire

### Ressources Officielles
- [Documentation Dash](https://dash.plotly.com/)
- [Galerie d'exemples Plotly](https://plotly.com/python/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)

### Tutoriels Recommandés
- [Dash Tutorial par Plotly](https://dash.plotly.com/tutorial)
- [Dash Bootstrap Components](https://dash-bootstrap-components.opensource.faculty.ai/)

---

## 🤝 Contribution

Les contributions sont les bienvenues ! Pour contribuer :

1. **Fork** le projet
2. Créer une **branche** (`git checkout -b feature/amelioration`)
3. **Commit** les changements (`git commit -m 'Ajout fonctionnalité X'`)
4. **Push** vers la branche (`git push origin feature/amelioration`)
5. Ouvrir une **Pull Request**

### Guidelines
- Suivre les conventions PEP 8 pour Python
- Documenter les nouvelles fonctionnalités
- Ajouter des tests si possible
- Mettre à jour le README si nécessaire

---

## 📝 Licence

Ce projet est sous licence **MIT** - voir le fichier [LICENSE](LICENSE) pour plus de détails.

---

## 👤 MARIE SOW

  
📧 Email : marie.sow@ism.edu.sn

---



## 📸 Captures d'Écran(voir dans le dossier images )

### Vue d'Ensemble - Onglet Principal
![Vue d'ensemble du dashboard](screenshots/dashboard-overview.png)
*Dashboard principal avec l'évolution mensuelle des admissions et les filtres d'analyse*

### Analyse Financière - Coûts par Pathologie
![Analyse des coûts par pathologie](screenshots/financial-analysis.png)
*Comparaison des coûts moyens de prise en charge selon les pathologies*

### Profil des Patients - Démographie
![Profil démographique des patients](screenshots/patient-demographics.png)
*Distribution des patients par catégorie d'âge et sexe*

### Distribution des Pathologies
![Distribution des pathologies](screenshots/pathologies-distribution.png)
*Fréquence des différentes pathologies prises en charge*

### Distribution Continue des Âges
![Histogramme des âges](screenshots/age-distribution.png)
*Répartition détaillée de l'âge des patients hospitalisés*

### Système de Filtrage
![Exemple de filtrage multi-critères](screenshots/filters-example.png)
*Filtres appliqués : Cardiologie × Hypertension × Soins spéciaux × 36-50 ans*

---

## 🔄 Changelog

### Version 1.0.0 (Janvier 2026)
- ✨ Première version stable
- 📊 11 visualisations interactives
- 🔍 Système de filtrage multi-critères
- 📱 Interface responsive
- 📈 Interprétations contextuelles

---

## 🗺️ Roadmap

### Version 1.1.0 (Q2 2026)
- [ ] Export des graphiques en PDF
- [ ] Téléchargement des données filtrées (CSV)
- [ ] Mode sombre (dark theme)
- [ ] Comparaison entre deux périodes

### Version 2.0.0 (Q3 2026)
- [ ] Système d'authentification
- [ ] Multi-hôpitaux (sélection de l'établissement)
- [ ] Prédictions ML (durée/coût)
- [ ] API REST pour intégration externe

---
