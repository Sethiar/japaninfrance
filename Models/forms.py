"""Classe des formulaires du site"""

from flask_wtf import FlaskForm, CSRFProtect
from wtforms import StringField, PasswordField, SubmitField, \
    EmailField, DateField, RadioField, HiddenField

from wtforms.validators import DataRequired, Length, Email


class CustomerSouscription(FlaskForm):
    """
    Formulaire de souscription pour les clients du site.

    :param nom: Nom du client.
    :param prenom: Prénom du client.
    :param email: Adresse e-mail du client.
    :param date_naissance: Date de naissance du client.
    :param genre: Genre du client (masculin, féminin ou non renseigné).
    :param submit: Bouton de soumission du formulaire.

    Exemple :
        form = CustomerSouscription()
      """

    nom = StringField("Nom", validators=[DataRequired()], render_kw={"placeholder": "Entrez votre nom"})
    prenom = StringField("Prénom", validators=[DataRequired()], render_kw={"placeholder": "Entrez votre prénom"})
    email = StringField("Email", validators=[DataRequired()], render_kw={"placeholder": "Entrez votre email"})
    date_naissance = DateField("Date de naissance", validators=[DataRequired()])
    genre = RadioField("Genre", choices=[("Masculin", "masculin"), ("Féminin", "féminin"), "Non renseigné"],
                       validators=[DataRequired()])
    submit = SubmitField("Souscrire aux conditions générales de vente du site www.japaninfrance.fr")
    """csrf_token = HiddenField()"""

    def __repr__(self):
        return f"SouscriptionForm(nom='{self.nom.data}', prénom='{self.prenom.data}', email='{self.email.data}'" \
               f", genre='{self.genre.data}', date de naissance='{self.date_naissance}')"


class AdminConnection(FlaskForm):
    """
    Formulaire de connexion pour les administrateurs du site.

    :param identifiant: Identifiant de l'administrateur.
    :param password: Mot de passe de l'administrateur.
    :param submit: Bouton de soumission du formulaire.

    Exemple :
        form = AdminConnection()
    """

    identifiant = StringField("identifiant", validators=[DataRequired()], render_kw={"placeholder": "Veuillez renseigner votre identifiant."})
    password = PasswordField("mot de passe", validators=[DataRequired()], render_kw={"placeholder": "Veuillez renseigner votre mot de passe"})
    submit = SubmitField("Se connecter")
    csrf_token = HiddenField()


class ConnectionCustomer(FlaskForm):
    """
    Formulaire de connexion pour les clients du site.

    :param pseudo: Pseudo du client.
    :param password: Mot de passe du client.
    :param submit: Bouton de soumission du formulaire.

    Exemple :
        form = ConnectionCustomer()
    """
    pseudo = StringField("pseudo", validators=[DataRequired()], render_kw={"placeholder": "Veuillez renseigner votre pseudo."})
    password = PasswordField("Mot de passe", validators=[DataRequired()], render_kw={"placeholder": "Veuillez renseigner votre mot de passe."})
    submit = SubmitField("Se connecter")
    csrf_token = HiddenField()

