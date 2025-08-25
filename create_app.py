"""Création de l'instance app"""

import os

from flask import Flask
from config import Config
"""Création de l'instance Flask"""


# Création de l'instance pour faciliter les tests
def create_app():
    """
L'instance est créée ici afin de faciliter le testing et la configuration de l'application
    """
    app = Flask("Japaninfrance")

    return app
