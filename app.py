"""Code de mon site de vente en ligne"""
import os
import bcrypt

from flask import Flask, render_template, redirect, url_for, \
    request, session

from Models import db
from Models.forms import CustomerSouscription, AdminConnection, ConnectionCustomer

from Models.admin import Admin
from Models.customer import Customer
from config import Config

from datetime import datetime
import secrets

"""from create_app import create_app
app, db = create_app()"""

app = Flask("Japaninfrance")

# Définition de la clé secrète.
app.secret_key = secrets.token_hex(16)

# Configuration de la base de données PostgreSQL.
app.config['SQLALCHEMY_DATABASE_URI'] = "postgresql://postgres:Monolithe8@localhost:5432/db_japaninfrance"

# Initialisation de la base de données
db.init_app(app)

# Tests des fonctions.
"""@app.route('/tests')
def calcul():
    resultat = moyenne()
    return str(resut)"""


# Redirection vers la page 401.
@app.errorhandler(401)
def acces_non_autorise(error):
    """
    :param error:
    :return:
    """
    return render_template("Fonctional/401.html"), 401


# Redirection vers la page 404.
@app.errorhandler(404)
def page_not_found(error):
    """
    :param error:
    :return:
    """
    return render_template("Fonctional/404.html"), 404


@app.route("/")
def landing_page():
    """
    Page d'accueil du site de vente www.japaninfrance.fr
    :return:
    """
    return render_template("Presentation/accueil.html")


@app.route("/figurines")
def figurines():
    """
Accès au catalogue des figurines
    :return:
    """
    return render_template("Presentation/figurines.html")


@app.route("/goodies")
def goodies():
    """
Accès au catalogue des goodies
    :return:
    """
    return render_template("Presentation/goodies.html")


@app.route("/cosplays")
def cosplays():
    """
Accès au catalogue des cosplays
    :return:
    """
    return render_template("Presentation/cosplays.html")


@app.route("/all_categories")
def all_items():
    """
Accès toutes catégories
    :return:
    """
    return render_template("Presentation/product_gallery.html")


'''
# Route utilisée pour accéder au back-end du site www.japaninfrance.fr
@app.route("/admin", method=["GET"])
#@login required
def back_end():
    """
Accès à la page du back-end du site www.japaninfrance.fr
    """
    # Pour accéder à cet écran, l'utilisateur doit être enregistré dans la table de données en tant que SuperAdmin.
    if current_user.is_active:
        # Permet l'affichage des enregistrements dansle back-end.
        produits = Produit.query.all()
        return render_template("Admin/back_end.html", produits=produits)
'''


@app.route("/connexion_admin")
def admin_connection():
    """
Formulaire de connexion pour administrateur
    :return:
    """
    form = AdminConnection()
    return render_template("Admin/admin_connection.html", form=form)


# Route permettant à l'administrateur de se connecter au back-end.

@app.route("/site_back-end", methods=["GET", "POST"])
def login_admin():
    """
       Gère l'authentification de l'administrateur pour accéder au back-end du site japoninfrance.fr.

       :return: Redirige l'administrateur vers la page back_end s'il est authentifié avec succès, sinon redirige vers la page de connexion admin_connection.
       """

    # création de l'instance du formulaire.
    form = AdminConnection()

    if request.method == 'POST':
        if form.validate_on_submit():
            identifiant = form.identifiant.data
            password = form.password.data

            # Validation de la connexion.
            admin = Admin.query.filter_by(identifiant=identifiant).first()
            if admin is not None and bcrypt.checkpw(password.encode('utf-8'), admin.password_hash):

                # Authentification réussie.
                if admin.has_role("SuperAdmin"):
                    app.logger.info(f"L'administrateur {admin.identifiant} s'est bien connecté.")

                    # Connexion de l'admin et stockage de ses informations dans la session.
                    session["logged_in"] = True
                    session["identifiant"] = admin.identifiant
                    session["user_id"] = admin.id

                    return redirect(url_for("back_end"))
                else:
                    app.logger.warning(
                        f"L'administrateur {admin.identifiant} n'a pas le rôle de SuperAdmin, ses possibilités sont restreintes.")
            else:
                app.logger.warning(
                    f"Tentative de connexion échouée avec l'identifiant {identifiant}. Veuillez réessayer avec un autre identifiant.")
                return redirect(url_for("admin_connection"))


# Route pour accéder à la déconnexion de l'admionistrateur.
@app.route("/déconnexion_admin")
def administrator_deconnection():
    """
Bouton pour se déconnecter en tant qu'administrateur
    :return:
    """
    return render_template("Admin/admin_deconnection.html")


@app.route("/souscription_utilisateur")
def user_souscription():
    """
       Affiche un formulaire permettant aux utilisateurs de s'inscrire sur le site.

       :return: Le code HTML représentant le formulaire de souscription.
    """
    form = CustomerSouscription()
    return render_template("User/form_user.html", form=form)


@app.route("/enregistrement_client", methods=['GET', 'POST'])
def user_recording():
    """
Enregistrement du client dans la base de données du site.
    """
    form = CustomerSouscription()
    if form.validate_on_submit():
        nom = form.nom.data
        prenom = form.prenom.data
        email = form.email.data
        date_naissance = form.date_naissance.data
        genre = form.genre.data

        # Conversion de la date d'une chaîne de caractère à un objet datetime.date
        date_naissance = datetime.strptime(form.date_naissance.data, "%Y-%m-%d").date()

        # Enregistrement dans la table "Customer".
        client = Customer(nom=nom, prenom=prenom, email=email, date_naissance=date_naissance, genre=genre)
        db.session.add(client)
        db.session.commit

        return redirect(url_for("all_item"))

    return render_template("User/form_user.html", form=form)


@app.route("/enregistrement_client/info")
def info_supercustomer():
    """
Affichage des informations concernant la souscription au site www.japaninfrance.fr
    """
    return render_template("User/informations_souscription.html")


@app.route("/connexion_utilisateur")
def user_connection():
    """
Formulaire de connexion pour utilisateur
    :return:
    """
    # Instanciation du formulaire de connexion utilisateur.
    form = ConnectionCustomer()
    return render_template("User/user_connection.html", form=form)


@app.route("/déconnexion_utilisateur")
def user_deconnection():
    """
Bouton our se déconnecter en tant qu'utilisateur
    :return:
    """
    return render_template("User/user_deconnection.html")


@app.route("/CGV")
def cgv():
    """
Conditions générales de vente du site.
    :return:
    """
    return render_template("Fonctional/CGV.html")


@app.route("/Politique_de_confidentialité")
def politique():
    """
Politique de confidentialité du site
    :return:
    """
    return render_template("Fonctional/politique.html")


@app.route("/mentions_légales")
def mentions():
    """
Mentions légales du site
    :return:
    """
    return render_template("Fonctional/mentions.html")


port = int(os.environ.get("PORT", 5000))
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=port, debug=True)
