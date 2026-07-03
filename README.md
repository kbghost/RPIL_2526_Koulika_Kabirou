# IFRI MentorLink

Application web monopage de mise en relation mentoré/mentor via un algorithme de matching (compétences + disponibilité horaire ± 1h).

## Stack
- Frontend : HTML5 / Tailwind CSS (CDN) / JavaScript (Fetch API)
- Backend : Python / Flask
- Base de données : SQLite (via Flask-SQLAlchemy)

## Lancement local

```bash
pip install -r requirements.txt
python app.py
```

Puis ouvrir **http://127.0.0.1:5000** dans le navigateur. La base `mentorlink.db` est créée et peuplée automatiquement (4 mentors) au premier lancement.

## Structure du projet

```
RPIL_2526_Kabirou_Koulika/
├── app.py
├── requirements.txt
├── README.md
└── templates/
    └── index.html
```

## Test rapide
- Recherche "Python" à 14h (sans filière) → Kabirou Koulika, score 2.
- Recherche "Algorithmique" à 15h → Kabirou Koulika (score 1) et Bruno Adjovi (score 1).
