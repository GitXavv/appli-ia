# Assistant IA local avec Docker Compose (par Xavier Olama)

Un assistant de discussion qui tourne entièrement sur la machine, sans clé API : une interface web Streamlit et le modèle llama3.2:1b servi par Ollama, chacun dans son conteneur.

## Lancer le projet

```
docker compose up -d --build
docker compose exec ollama ollama pull llama3.2:1b
```

Le modèle (environ 1,3 Go) n'est téléchargé qu'une fois : il reste dans le volume ollama-data.

## Utiliser l'interface

Ouvrir http://localhost:8501 dans un navigateur.

Le modèle et le prompt système se changent avec les variables MODEL et SYSTEM_PROMPT du fichier docker-compose.yml.
