"""
Configuration de la base de données pour le site de vente en ligne www.japaninfrance.fr.

Ce script configure la connexion à la base de données PostgreSQL utilisée par le site web www.japaninfrance.fr. Il utilise la bibliothèque psycopg2 pour établir une connexion à la base de données et exécuter des requêtes SQL.

Paramètres de la base de données :
    - User : Le nom d'utilisateur pour se connecter à la base de données PostgreSQL.
    - Password : Le mot de passe associé à l'utilisateur pour l'authentification.
    - Host : L'adresse IP ou le nom d'hôte de la machine où PostgreSQL est installé.
    - Port : Le numéro de port sur lequel PostgreSQL écoute les connexions.
    - Database : Le nom de la base de données à laquelle se connecter.

Remarque : Assurez-vous que les informations d'authentification et de connexion sont correctes et sécurisées avant de les utiliser en production.

Exemple d'utilisation :
    # Établir une connexion à la base de données
    conn = psycopg2.connect(
        user="postgres",
        password="Monolithe8",
        host="localhost",
        port="5432",
        database="db_japaninfrance"
    )

    # Créer un curseur pour exécuter des requêtes SQL
    cur = conn.cursor()

    # Exécuter une requête pour afficher la version de PostgreSQL
    cur.execute("SELECT version();")
    version = cur.fetchone()
    print("Version : ", version, "\n")

Cette configuration doit être adaptée à l'environnement de développement ou de production de votre site web, en fournissant les informations de connexion appropriées à la base de données.
"""


import psycopg2

# Paramètres de la base de données db_japaninfrance

conn = psycopg2.connect(
    user="postgres",
    password="Monolithe8",
    host="localhost",
    port="5432",
    database="db_japaninfrance"
    )

# Création du curseur pour pouvoir faire agir sur la database

cur = conn.cursor()


# Afficher la version de la base de PostgreSQL

cur.execute("SELECT version();")
version = cur.fetchone()
print("Version : ", version, "\n")

