<h1 align="center">🧪 TextLab — Projet Lab 1</h1>

<p align="center">
  Application web multi-tâches de NLP construite avec <b>Gradio</b> et <b>Hugging Face Transformers</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Gradio-UI-F97316" alt="Gradio">
  <img src="https://img.shields.io/badge/Transformers-Hugging%20Face-FFD21E?logo=huggingface&logoColor=black" alt="Transformers">
  <img src="https://img.shields.io/badge/Niveau-Master%202-blue" alt="Master 2">
</p>

<p align="center">
  <a href="https://huggingface.co/spaces/sylvain-datascience/textlab-sylvain"><b>🚀 Voir la démo en ligne</b></a>
</p>

---

**Auteur :** Sylvain Kabange Mbuya
**Contexte :** Lab 1 — Transformers · Hugging Face · Gradio · Niveau Master 2

TextLab regroupe plusieurs fonctionnalités de NLP (Traitement du Langage Naturel) dans une seule interface, en s'appuyant sur de petits modèles de la famille BERT. Le projet combine **une application interactive** et **une analyse critique des modèles** (précision par catégorie, cas d'échec, tokenisation, attention).

## 📑 Sommaire

- [Aperçu](#-aperçu)
- [Fonctionnalités](#-fonctionnalités)
- [Démonstration de l'application](#-démonstration-de-lapplication)
- [Évaluation et analyses](#-évaluation-et-analyses)
- [Résultats clés](#-résultats-clés)
- [Installation et lancement](#️-installation-et-lancement)
- [Structure du projet](#-structure-du-projet)
- [Technologies](#-technologies)
- [Compétences démontrées](#-compétences-démontrées)

## 📸 Aperçu

<p align="center">
  <img src="Image/sentiment.png" alt="Aperçu de l'application TextLab" width="80%">
</p>
<p align="center"><i>Interface TextLab : un onglet par tâche, résultats affichés avec les scores de confiance.</i></p>

## 🚀 Fonctionnalités

| # | Onglet | Tâche | Description |
|---|--------|-------|-------------|
| 1 | **Sentiment** | Classification | Analyse de sentiment binaire (POSITIF / NÉGATIF) avec score de confiance |
| 2 | **Entités** | NER | Reconnaissance d'entités nommées (personnes, organisations, lieux) |
| 3 | **Remplissez le champ vide** | Masked Language Modeling | Prédiction du mot manquant dans une phrase contenant `[MASK]` |
| 4 | **Zero-shot** | Classification sans entraînement | Classement d'un texte dans des catégories définies par l'utilisateur |
| 5 | **Recherche FAQ** | Recherche sémantique | Retrouve la question fréquente la plus proche d'une requête |
| 6 | **Recherche sémantique** *(extension)* | Recherche sur document | Upload d'un fichier `.txt` et recherche des passages les plus pertinents |

## 🖥️ Démonstration de l'application

<table>
  <tr>
    <td width="50%" valign="top">
      <b>1. Analyse de sentiment</b><br><br>
      <img src="Image/sentiment.png" alt="Analyse de sentiment" width="100%"><br><br>
      Le texte <i>« Excellent rapport qualité-prix ! »</i> est classé <b>POSITIF</b> avec une confiance proche de 100 %. Des exemples cliquables permettent de tester rapidement l'outil.
    </td>
    <td width="50%" valign="top">
      <b>2. Reconnaissance d'entités nommées</b><br><br>
      <img src="Image/entites.png" alt="Reconnaissance d'entités nommées" width="100%"><br><br>
      Sur <i>« Angela Merkel visited the Google office in Zurich last Tuesday »</i>, le modèle identifie <b>Angela Merkel</b> (PER), <b>Google</b> (ORG) et <b>Zurich</b> (LOC), avec surlignage coloré par type.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <b>3. Fill-mask (mot masqué)</b><br><br>
      <img src="Image/fillmask.png" alt="Fill-mask" width="100%"><br><br>
      Pour <i>« Paris is the [MASK] of France. »</i>, le modèle propose les mots les plus probables avec leur score. Un curseur règle le nombre de prédictions affichées.
    </td>
    <td width="50%" valign="top">
      <b>4. Classification Zero-shot</b><br><br>
      <img src="Image/zeroshot.png" alt="Classification Zero-shot" width="100%"><br><br>
      Le texte <i>« My parcel never arrived »</i> est classé parmi des étiquettes libres (<i>billing, bug report, shipping</i>) sans aucun entraînement spécifique. <b>Shipping</b> ressort en tête.
    </td>
  </tr>
</table>

## 📊 Évaluation et analyses

Au-delà de l'interface, le notebook analyse **où** et **pourquoi** les modèles réussissent ou échouent.

<table>
  <tr>
    <td width="50%" valign="top">
      <b>Précision globale et par catégorie</b><br><br>
      <img src="Image/accuracy.png" alt="Précision par catégorie" width="100%"><br><br>
      La fonction <code>accuracy_by_tag</code> calcule la précision globale (<b>0,896</b>) et par catégorie, triée du pire au meilleur. Les catégories <i>sarcasm</i> (0,500) et <i>slang</i> (0,667) sont les plus difficiles.
    </td>
    <td width="50%" valign="top">
      <b>Cas piégeux (TODO 1)</b><br><br>
      <img src="Image/accuracy_todo1.png" alt="Cas piégeux" width="100%"><br><br>
      Cinq phrases difficiles (négation, sarcasme, texte mixte, autre langue, jargon). Le modèle est <b>trompé 1 fois sur 5</b> : le sarcasme <i>« Oh great, another update that breaks everything »</i> est prédit POSITIF avec 99,8 % de confiance.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <b>Statistiques de tokenisation</b><br><br>
      <img src="Image/token_stats.png" alt="Statistiques des tokens" width="100%"><br><br>
      Comparaison mots / tokens / tokens par mot selon le type de texte. L'anglais est le plus efficace (1,08), le français plus coûteux (1,80), et le mot allemand composé est découpé en <b>12 tokens</b>.
    </td>
    <td width="50%" valign="top">
      <b>Matrice d'attention</b><br><br>
      <img src="Image/matrice.png" alt="Matrice d'attention" width="100%"><br><br>
      Carte de chaleur de l'attention (couche 3, tête 0) sur <i>« the animal didn't cross the street because it was too tired »</i>. Elle montre quels tokens « regardent » quels autres, avec une forte attention portée au token <code>[CLS]</code>.
    </td>
  </tr>
</table>

## 🔑 Résultats clés

| Constat | Détail |
|---------|--------|
| **Précision globale** | 0,896 sur le jeu d'évaluation |
| **Points faibles** | Sarcasme (0,500) et argot (0,667) |
| **Robustesse** | Précision de 1,000 sur les cas simples, la négation et les textes mixtes |
| **Confiance trompeuse** | Un sarcasme est mal classé avec 99,8 % de confiance : une confiance élevée ne garantit pas une bonne prédiction |
| **Autre langue** | Le français est classé correctement mais avec une confiance faible (0,624) |
| **Tokenisation** | Les langues autres que l'anglais et les mots composés génèrent beaucoup plus de tokens |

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
├── Carnets/            # Notebooks Jupyter
├── Données/            # Jeux de données
├── DEVOIR/             # Livrables du devoir
├── Image/              # Captures d'écran et graphiques du README
├── Transformers_what_can_they_do….ipynb
├── check_setup.py      # Vérification de l'environnement
├── failure_log.md      # Journal des cas d'échec des modèles
├── .gitignore
└── README.md
```

## 🧰 Technologies

- [Python](https://www.python.org/)
- [Gradio](https://www.gradio.app/) : interface web
- [Hugging Face Transformers](https://huggingface.co/docs/transformers) : modèles de NLP
- [Hugging Face Spaces](https://huggingface.co/spaces) : déploiement
- Pandas : analyse des résultats
- Matplotlib : visualisation (matrice d'attention)

## 🎯 Compétences démontrées

- Utilisation de modèles pré-entraînés (classification, NER, fill-mask, zero-shot)
- Construction et déploiement d'une application d'IA avec Gradio sur Hugging Face Spaces
- Évaluation critique : métriques par catégorie, analyse des échecs, limites des modèles
- Compréhension du fonctionnement interne des Transformers : tokenisation et mécanisme d'attention

## 👤 Auteur

**Sylvain Kabange Mbuya** — Master 2 · [Profil GitHub](https://github.com/kabangesylvain-ui)
