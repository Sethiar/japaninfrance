"""Modèle de la table SuperCustomer"""

from . import db
from .customer import Customer

import logging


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


class SuperCustomer(Customer):
    # Nom de la table dans la base de données.
    __tablename__ = "supercustomer"

    # Identifiant unique du SuperCustomer lié à la table customer.
    id = db.Column(db.Integer, db.ForeignKey("customer.id"), primary_key=True)
    # Définition d'un rôle pour le SuperClient.
    role = db.Column(db.String(20), nullable=False)
    # Pseudo du SuperCustomer
    pseudo = db.Column(db.String(30), unique=True, nullable=False)
    # Mot de passe hashé à enregistrer.
    password_hash = db.Column(db.LargeBinary(120), nullable=False)
    # Salage du mot de passe.
    salt = db.Column(db.LargeBinary(254), nullable=False)

    # Relation avec la table de données Customer.
    customer = db.relationship("Customer", backref="supercustomer", uselist=False)

    def __repr__(self):
        return f"supercustomer(id='{self.id}', role='{self.role}', pseudo='{self.pseudo}')"

    # Méthode pour l'authentification du supercustomer avec Flask-login.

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
