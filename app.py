from flask import Flask, request, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(BASE_DIR, 'mentorlink.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# -----------------------------
# MODELE
# -----------------------------
class Mentor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    matieres = db.Column(db.String(255), nullable=False)  # ex: "Python, Algorithmique, Réseaux"
    disponibilite = db.Column(db.Integer, nullable=False)  # ex: 14 pour 14h00
    filiere = db.Column(db.String(100), nullable=False)
    format_mentorat = db.Column(db.String(50), nullable=False)  # 'Présentiel', 'En ligne', 'Les deux'

    def to_dict(self):
        return {
            "id": self.id,
            "nom": self.nom,
            "matieres": self.matieres,
            "disponibilite": self.disponibilite,
            "filiere": self.filiere,
            "format_mentorat": self.format_mentorat,
        }


# -----------------------------
# SEEDING
# -----------------------------
def seed_database():
    if Mentor.query.count() > 0:
        return

    mentors = [
        Mentor(
            nom="Kabirou Koulika",
            matieres="Programmation Python, Algorithmique, Langage C",
            disponibilite=14,
            filiere="Génie Logiciel",
            format_mentorat="Les deux",
        ),
        Mentor(
            nom="Bruno Adjovi",
            matieres="Algèbre linéaire et applications, Analyse et applications, Logique, arithmétique et applications",
            disponibilite=16,
            filiere="Informatique Générale",
            format_mentorat="Présentiel",
        ),
        Mentor(
            nom="Sandra Houngbédji",
            matieres="Développement web, Infographie, SGBD et langage SQL",
            disponibilite=18,
            filiere="Génie Logiciel",
            format_mentorat="En ligne",
        ),
        Mentor(
            nom="Aïcha Zannou",
            matieres="Architecture et typologie des réseaux informatiques, Administration des réseaux sous Windows/Linux, Utilisation et administration sous Windows/Linux",
            disponibilite=10,
            filiere="Réseaux et Télécommunications",
            format_mentorat="En ligne",
        ),
        Mentor(
            nom="Éric Dossou-Yovo",
            matieres="Programmation Python, Recherche opérationnelle et applications, Théorie des graphes et applications",
            disponibilite=9,
            filiere="Intelligence Artificielle",
            format_mentorat="En ligne",
        ),
        Mentor(
            nom="Marina Codjo",
            matieres="Infographie, Développement web, Techniques d'expression écrite et orale",
            disponibilite=11,
            filiere="Design Numérique",
            format_mentorat="Présentiel",
        ),
        Mentor(
            nom="Fabrice Sonon",
            matieres="Architecture et typologie des réseaux informatiques, Utilisation et administration sous Windows/Linux, Administration des réseaux sous Windows/Linux",
            disponibilite=15,
            filiere="Réseaux et Télécommunications",
            format_mentorat="Les deux",
        ),
        Mentor(
            nom="Yasmine Alassane",
            matieres="Théorie des bases de donnée, SGBD et langage SQL, Outils de base en informatique",
            disponibilite=17,
            filiere="Systèmes et Cloud",
            format_mentorat="En ligne",
        ),
        Mentor(
            nom="Prisca Gbaguidi",
            matieres="Langage C, Algorithmique, Outils de base en informatique",
            disponibilite=13,
            filiere="Génie Logiciel",
            format_mentorat="Les deux",
        ),
        Mentor(
            nom="Judicaël Amoussou",
            matieres="Déontologie et droit liés aux TIC, Projet intégrateur, Techniques d'expression écrite et orale",
            disponibilite=19,
            filiere="Management des Systèmes d'Information",
            format_mentorat="Présentiel",
        ),
        Mentor(
            nom="Nadège Kpossou",
            matieres="Anglais technique, Techniques d'expression écrite et orale, Déontologie et droit liés aux TIC",
            disponibilite=8,
            filiere="Sciences Humaines Appliquées",
            format_mentorat="En ligne",
        ),
        Mentor(
            nom="Ousmane Baba-Moussa",
            matieres="Statistiques descriptives et applications, Analyse combinatoire, Recherche opérationnelle et applications",
            disponibilite=20,
            filiere="Intelligence Artificielle",
            format_mentorat="Les deux",
        ),
        Mentor(
            nom="Christelle Adéyèmi",
            matieres="Suites et séries numériques, Équations différentielles et calcul intégral, Analyse et applications",
            disponibilite=12,
            filiere="Sciences Fondamentales",
            format_mentorat="Présentiel",
        ),
        Mentor(
            nom="Wilfried Tossou",
            matieres="Théorie des graphes et applications, Recherche opérationnelle et applications, Algorithmique",
            disponibilite=15,
            filiere="Informatique Générale",
            format_mentorat="En ligne",
        ),
        Mentor(
            nom="Grace Assogba",
            matieres="Programmation Python, Développement web, Théorie des bases de donnée",
            disponibilite=10,
            filiere="Génie Logiciel",
            format_mentorat="Les deux",
        ),
        Mentor(
            nom="Hermann Loko",
            matieres="Langage C, Logique, arithmétique et applications, Algorithmique",
            disponibilite=9,
            filiere="Informatique Générale",
            format_mentorat="Présentiel",
        ),
        Mentor(
            nom="Sylvie Hounkpé",
            matieres="Anglais technique, Projet intégrateur, Techniques d'expression écrite et orale",
            disponibilite=16,
            filiere="Sciences Humaines Appliquées",
            format_mentorat="En ligne",
        ),
        Mentor(
            nom="Landry Agbodjan",
            matieres="SGBD et langage SQL, Théorie des bases de donnée, Programmation Python",
            disponibilite=18,
            filiere="Génie Logiciel",
            format_mentorat="Les deux",
        ),
        Mentor(
            nom="Carine Djossou",
            matieres="Statistiques descriptives et applications, Algèbre linéaire et applications, Analyse combinatoire",
            disponibilite=14,
            filiere="Sciences Fondamentales",
            format_mentorat="En ligne",
        ),
        Mentor(
            nom="Steeve Kindji",
            matieres="Utilisation et administration sous Windows/Linux, Outils de base en informatique, Architecture et typologie des réseaux informatiques",
            disponibilite=11,
            filiere="Réseaux et Télécommunications",
            format_mentorat="Présentiel",
        ),
        Mentor(
            nom="Fabiola Zinsou",
            matieres="Suites et séries numériques, Équations différentielles et calcul intégral, Analyse et applications",
            disponibilite=13,
            filiere="Sciences Fondamentales",
            format_mentorat="En ligne",
        ),
        Mentor(
            nom="Romuald Hessou",
            matieres="Théorie des bases de donnée, SGBD et langage SQL, Développement web",
            disponibilite=17,
            filiere="Génie Logiciel",
            format_mentorat="Les deux",
        ),
    ]

    db.session.bulk_save_objects(mentors)
    db.session.commit()


with app.app_context():
    db.create_all()
    seed_database()


# -----------------------------
# ROUTES
# -----------------------------
@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/search', methods=['GET'])
def search_mentors():
    try:
        heure_souhaitee = int(request.args.get('heure', -1))
    except (ValueError, TypeError):
        return jsonify({"error": "L'heure souhaitée doit être un nombre entier."}), 400

    matiere_recherchee = request.args.get('matiere', '').strip().lower()
    filiere_recherchee = request.args.get('filiere', '').strip().lower()

    if not matiere_recherchee:
        return jsonify({"error": "La matière recherchée est obligatoire."}), 400

    mentors = Mentor.query.all()
    resultats = []

    matieres_demandees = [m.strip().lower() for m in matiere_recherchee.split(',') if m.strip()]

    for mentor in mentors:
        matieres_mentor = [m.strip().lower() for m in mentor.matieres.split(',')]

        # 1. Compatibilité des compétences (au moins une matière commune)
        matieres_communes = [m for m in matieres_demandees if m in matieres_mentor]
        if not matieres_communes:
            continue

        # 2. Tolérance horaire (± 1 heure)
        ecart_horaire = abs(mentor.disponibilite - heure_souhaitee)
        if ecart_horaire > 1:
            continue

        # Filtre optionnel sur la filière
        if filiere_recherchee and filiere_recherchee not in mentor.filiere.lower():
            continue

        # 3. Calcul du score
        score = len(matieres_communes)
        if ecart_horaire == 0:
            score += 1

        resultat = mentor.to_dict()
        resultat["matieres_communes"] = [m.title() for m in matieres_communes]
        resultat["score"] = score
        resultats.append(resultat)

    resultats.sort(key=lambda x: x["score"], reverse=True)

    return jsonify({"count": len(resultats), "resultats": resultats})


if __name__ == '__main__':
    app.run(debug=True)
