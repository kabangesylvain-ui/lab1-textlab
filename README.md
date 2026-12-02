# TextLab — Projet Lab 1

**Auteur :** Sylvain Kabange Mbuya
**Contexte :** Lab 1 — Transformers · Hugging Face · Gradio · Master's level

TextLab est une application web multi-tâches construite avec **Gradio** et **Hugging Face Transformers**. Elle regroupe six fonctionnalités de NLP (Traitement du Langage Naturel) basées sur de petits modèles de la famille BERT.

## 🌐 Application en ligne
L'application est déployée et accessible ici : [TextLab sur Hugging Face](https://huggingface.co/spaces/sylvain-datascience/textlab-sylvain)

## 📸 Aperçu

![Aperçu de l'application](screenshot.png)

## 🚀 Fonctionnalités

1. **Sentiment** : Analyse de sentiment binaire (POSITIF / NÉGATIF).
2. **Entités** : Reconnaissance d'entités nommées (Personnes, Organisations, Lieux).
3. **Remplissez le champ vide** : Prédiction de mots masqués (Masked Language Modeling).
4. **Zero-shot** : Classification de texte dans des catégories définies par l'utilisateur.
5. **Recherche FAQ** : Recherche sémantique dans une liste de questions fréquentes.
6. **Recherche sémantique** (Extension) : Upload d'un fichier `.txt` et recherche des passages les plus pertinents.

![Accuracy](accuracy.png)
![Entités](entites.png)
![Fill-mask](fillmask.png)
![Matrice](matrice.png)
![Sentiment](sentiment.png)
![Token stats](token_stats.png)
![Zero-shot](zeroshot.png)


## 🛠️ Installation et Lancement

### Prérequis
- Python 3.9 ou supérieur
- Un environnement virtuel (recommandé)

### Étapes

1. **Cloner le dépôt ou télécharger les fichiers.**
2. **Créer et activer l'environnement virtuel :**
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux
   source .venv/bin/activate
