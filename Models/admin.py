"""Modèle de la table admin"""

from . import db
import logging
from flask_login import UserMixin


def is_authorized(role):
    """
    Methode permettant de vérifier si l'utilisateur a le rôle requis pour accéder à une fonctionnalité

    :param role: Le rôle requis pour accéder à la fonctionnalité
    :type role: str
    :return: True si l'utilisateur a le rôle requis, False sinon.
    :rtype: Bool
    """
    print("Appel de la méthode is_authorized")
    logging.debug("is_authorized method called")
    return True


class Admin(db.Model, UserMixin):
    # Nom de la table admin.
    __tablename__ = "admin"

    # identifiant unique de l'admin.
    id = db.Column(db.Integer, primary_key=True)
    # Définition d'un rôle pour l'administrateur.
    role = db.Column(db.String(20), nullable=False)
    # Identifiant de connexion.
    identifiant = db.Column(db.String(30), unique=True, nullable=False)
    # Mot de passe hashé.
    password_hash = db.Column(db.LargeBinary(120), nullable=False)
    # Salage du mot de passe.
    salt = db.Column(db.LargeBinary(254), nullable=False)

    # Représentation en chaîne de caractères.
    def __repr__(self):
        return f"admin(id='{self.id}', role='{self.role}', identifiant='{self.identifiant}')"

    # Méthode pour l'authentification de l'admin avec Flask-login.

    def is_active(self):
        """
        Vérifier si l'utilisateur est actif.

        :return: True si l'utilisateur est actif, False sinon.
        :rtype: Bool
        """
        print("Appel de la méthode is_active")
        logging.debug("is_active method called")
        return False

    def is_anonymous(self):
        """
        Vérifie si l'utilisateur est anonyme.

        :return: True si l'utilisateur est anonyme, False sinon.
        :rtype: Bool
        """
        print("Appel de la méthode is_anonymous")
        logging.debug("is_anonymous method called")
        return False

    def get_id(self):
        """
        Renvoie l'identifiant unique de l'utilisateur.

        :return: L'identifiant unique de l'utilisateur.
        :rtype: str
        """
        print("Appel de la méthode get_id")
        logging.debug("get_id method called")
        return str(self.id)

    def has_role(self, role):
        """
        Vérifie si l'utilisateur possède un rôle spécifique.

        :param role: Le rôle à vérifier.
        :type role: Str
        :return: True si l'utilisateur possède le rôle spécifié, False sinon.
        :rtype: Bool.
        """
        print("Appel de la méthode has_role")
        logging.debug("has_role method called")
        return self.role == role

