# Programmation asynchrone en Python et Django

## 1. Introduction

La programmation asynchrone est un modèle d'exécution dans lequel, pendant qu'une opération attend (réponse d'Internet, base de données, fichier), le programme peut en faire avancer d'autres.

## 2. Objectifs

- Comprendre le fonctionnement de la programmation asynchrone.
- Découvrir son utilisation en Python (`async`, `await`, `asyncio`).
- Comprendre son implémentation dans Django.
- Réaliser une démonstration pratique.

## 3. Fonctionnement

Quand une fonction `async` arrive sur un `await`, elle se met en pause et laisse les autres tâches avancer. Elle reprend quand le résultat est prêt.

Exemple : un serveur de restaurant donne la commande à la cuisine, puis sert d'autres tables sans attendre.

## 4. Technologies utilisées

- Python (`asyncio`)
- Django (vues asynchrones, ASGI)
- Uvicorn
- Git
- GitHub

## 5. Démonstration pratique

Une vue asynchrone dit bonjour à 3 personnes. Chaque bonjour prend 2 secondes, mais les attentes se font en même temps : la page répond en environ 2 secondes.

```bash
pip install django uvicorn
uvicorn demo:application
```

Puis ouvrir http://127.0.0.1:8000

## 6. Auteur

Travail de groupe réalisé dans le cadre d'un exposé académique sur la programmation synchrone et asynchrone en Python.

Partie « asynchrone » : TAKOUGNADI Essowe Prisca
