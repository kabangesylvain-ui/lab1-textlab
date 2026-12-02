# TextLab — Projet Lab 1

**Auteur :** Sylvain Kabange Mbuya
**Contexte :** Lab 1 — Transformers · Hugging Face · Gradio · Niveau Master 2

TextLab est une application web multi-tâches construite avec **Gradio** et **Hugging Face Transformers**. Elle regroupe six fonctionnalités de NLP (Traitement du Langage Naturel) basées sur de petits modèles de la famille BERT.

## 🌐 Application en ligne

L'application est déployée et accessible ici : [TextLab sur Hugging Face](https://huggingface.co/spaces/sylvain-datascience/textlab-sylvain)

## 📸 Aperçu

![Aperçu de l'application](sentiment.png)

## 🚀 Fonctionnalités

1. **Sentiment** : analyse de sentiment binaire (POSITIF / NÉGATIF).
2. **Entités** : reconnaissance d'entités nommées (Personnes, Organisations, Lieux).
3. **Remplissez le champ vide** : prédiction de mots masqués (Masked Language Modeling).
4. **Zero-shot** : classification de texte dans des catégories définies par l'utilisateur.
5. **Recherche FAQ** : recherche sémantique dans une liste de questions fréquentes.
6. **Recherche sémantique** (extension) : upload d'un fichier `.txt` et recherche des passages les plus pertinents.

## 📸 Aperçu

![Aperçu de l'application](Image/sentiment.png)

## 🖼️ Captures d'écran

### Analyse de sentiment
![Sentiment](Image/sentiment.png)

### Reconnaissance d'entités nommées
![Entités](Image/entites.png)

### Remplissez le champ vide (Fill-mask)
![Fill-mask](Image/fillmask.png)

### Classification Zero-shot
![Zero-shot](Image/zeroshot.png)

## 📊 Évaluation et analyses

### Accuracy
![Accuracy](Image/accuracy.png)

### Accuracy (TODO 1)
![Accuracy TODO 1](Image/accuracy_todo1.png)

### Statistiques des tokens
![Token stats](Image/token_stats.png)

### Matrice
![Matrice](Image/matrice.png)


## 🛠️ Installation et lancement

### Prérequis

- Python 3.9 ou supérieur
- Git
- Un environnement virtuel (recommandé)

### Étapes

1. **Cloner le dépôt :**
   ```bash
   git clone https://github.com/kabangesylvain-ui/lab1-textlab.git
   cd lab1-textlab
   ```

2. **Créer et activer l'environnement virtuel :**
   ```bash
   python -m venv .venv

   # Windows (CMD / PowerShell)
   .venv\Scripts\activate

   # Windows (Git Bash)
   source .venv/Scripts/activate

   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Installer les dépendances :**
   ```bash
   pip install -r requirements.txt
   ```
   Si le fichier `requirements.txt` n'existe pas, installez les paquets principaux :
   ```bash
   pip install gradio transformers torch sentence-transformers
   ```

4. **Lancer l'application :**
   ```bash
   python app.py
   ```

5. **Ouvrir l'interface** dans le navigateur à l'adresse affichée dans le terminal (par défaut : http://127.0.0.1:7860).

> Au premier lancement, les modèles Hugging Face sont téléchargés automatiquement. Une connexion internet est donc nécessaire, et cette étape peut prendre quelques minutes.

## 📁 Structure du projet

```
lab1-textlab/
├── app.py              # Application Gradio (point d'entrée)
├── requirements.txt    # Dépendances Python
├── README.md           # Ce fichier
└── *.png               # Captures d'écran et graphiques utilisés dans le README
```

## 🧰 Technologies

- [Python](https://www.python.org/)
- [Gradio](https://www.gradio.app/) : interface web
- [Hugging Face Transformers](https://huggingface.co/docs/transformers) : modèles de NLP
- [Hugging Face Spaces](https://huggingface.co/spaces) : déploiement

## 👤 Auteur

**Sylvain Kabange Mbuya** — Master 2
