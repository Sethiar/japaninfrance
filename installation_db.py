"""
Ce fichier installe les tables de données pour enregistrer les informations des utilisateurs, des administrateurs et des commandes.

Ce fichier définit plusieurs modèles de données SQLAlchemy pour représenter les entités métier de l'application, telles que les administrateurs et les clients.

Classes de modèles de données :
    - Admin : Représente un administrateur de l'application avec un identifiant unique, un rôle, un identifiant et un mot de passe hashé.
    - Customer : Représente un client de l'application avec un identifiant unique, un nom, un prénom, une adresse e-mail, une date de naissance et un genre.
    - SuperCustomer : Représente un client avec des privilèges supplémentaires, étend la classe Customer avec des champs supplémentaires comme un pseudo unique et un mot de passe hashé.

Les tables sont créées dans ce contexte d'application Flask pour s'assurer qu'elles sont installées correctement.
"""

"""
Exemple d'utilisation :
    # Création d'un nouvel administrateur
    new_admin = Admin(role='admin', identifiant='admin', password_hash='hashed_password', salt='salt')
    db.session.add(new_admin)
    db.session.commit()

    # Création d'un nouveau client
    new_customer = Customer(nom='John', prenom='Doe', email='john@example.com', date_naissance='1990-01-01', genre='Masculin')
    db.session.add(new_customer)
    db.session.commit()

    # Création d'un super client
    new_super_customer = SuperCustomer(role='super', pseudo='superuser', password_hash='hashed_password', salt='salt', customer=new_customer)
    db.session.add(new_super_customer)
    db.session.commit()
"""

from Models import db
from flask_login import UserMixin
from app import app

# L'installation des tables doit se faire dans ce contexte.
with app.app_context():
    class Admin(db.Model, UserMixin):
        # Nom de la table administrateur.
        __tablename__ = "admin"
        # Cette ligne permet de recréer la table si désintallation complète sans message d'erreur de SQLachemy
        __table_args__ = {"extend_existing": True}

        # Id unique de l'admin.
        id = db.Column(db.Integer, primary_key=True)
        # Définition d'un rôle pour l'admin.
        role = db.Column(db.String(20), nullable=False)
        # Identifiant de l'admin.
        identifiant = db.Column(db.String(30), unique=True, nullable=False)
        # Le mot de passe hashé.
        password_hash = db.Column(db.LargeBinary(255), nullable=False)
        # Salage du mot de passe.
        salt = db.Column(db.LargeBinary(254), nullable=False)


    # Modèle de la table client.
    class Customer(db.Model, UserMixin):
        # Nom de la table dans la base de données.
        __tablename__ = "customer"
        # Cette ligne permet de recréer la table si désintallation complète sans message d'erreur de SQLAlchemy.
        __table_args__ = {"extend_existing": True}

        # Id unique du client.
        id = db.Column(db.Integer, primary_key=True)
        # Nom du client.
        nom = db.Column(db.String(30), nullable=False)
        # Prénom du client.
        prenom = db.Column(db.String(30), nullable=False)
        # Email du client.
        email = db.Column(db.String(255), nullable=False)
        # Date de naissance du client.
        date_naissance = db.Column(db.Date, nullable=False)
        # Genre du client.
        genre = db.Column(db.String(15), nullable=False)

    # Modèle de la classe SuperCustomer.
    class SuperCustomer(Customer):
        # Nom de la table SuperCustomer
        __tablename__ = "supercustomer"
        # Cette ligne permet de recréer la table si désintallation complète sans message d'erreur de SQLAchemy
        __table_args__ = {"extend_existing": True}

        # Identifiant unique du SuperClient lié à la table client.
        id = db.Column(db.Integer, db.ForeignKey("customer.id"), primary_key=True)
        # Définition d'un rôle pour le superCustomer.
        role = db.Column(db.String(20), nullable=False)
        # Pseudo du SuperCustomer.*
        pseudo = db.Column(db.String(30), nullable=False,  unique=True)
        # Mot de passe hashé à enregistrer.
        password_hash = db.Column(db.LargeBinary(120), nullable=False)
        # Salage du mot de passe.
        salt = db.Column(db.LargeBinary(254), nullable=False)

        # Relation avec la table de données Customer.
        customer = db.relationship("Customer", backref="supercustomer", uselist=False)


    # Création de toutes les tables à partir de leur classe.
    db.create_all()

    print("Félicitation, toutes vos tables ont été installées.")
