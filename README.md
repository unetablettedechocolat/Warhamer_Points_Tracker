# Warhamer_Points_Tracker

## Lancer le backend avec Docker

Depuis le dossier `backend`, créez votre fichier de configuration puis démarrez Django et PostgreSQL :

```sh
cp .env.example .env
# Modifiez le mot de passe dans .env
docker compose up --build
```

Le backend est disponible sur <http://localhost:8000>. Les migrations Django sont appliquées au démarrage et les données PostgreSQL restent dans le volume Docker `postgres_data`.

Pour créer un compte administrateur :

```sh
docker compose exec web python manage.py createsuperuser
```

En dehors de Docker, si `DB_HOST` n'est pas défini, Django continue d'utiliser SQLite.

Pour lancer le serveur django :
```sh
python3  manage.py runserver 8000 #ou 8001 si occupé
```

./manage.py check  -> vérifie les cohérences