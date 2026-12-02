## SYLVAIN
# TextLab — Projet Lab 1

TextLab est une application web multi-tâches construite avec **Gradio** et **Hugging Face Transformers**. Elle regroupe six fonctionnalités de NLP (Traitement du Langage Naturel) basées sur de petits modèles de la famille BERT.

## 📸 Aperçu

![Aperçu de l'application](screenshot.png)

## 🚀 Fonctionnalités

1. **Sentiment** : Analyse de sentiment binaire (POSITIF / NÉGATIF).
2. **Entités** : Reconnaissance d'entités nommées (Personnes, Orga
3.nisations, Lieux).
6. **Remplissez le champ vide** : Prédiction de mots masqués (Masked Language Modeling).
7. **Zero-shot** : Classification de texte dans des catégories définies par l'utilisateur.
8. **Recherche FAQ** : Recherche sémantique dans une liste de questions fréquentes.
9. **Recherche sémantique** (Extension) : Upload d'un fichier `.txt` et recherche des passages les plus pertinents.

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

   ## 🌐 Application en ligne
L'application est déployée et accessible ici : [TextLab sur Hugging Face](https://huggingface.co/spaces/sylvain-datascience/textlab-sylvain)



# Lab 1 — From `pipeline()` to a working NLP app
**Transformers · Hugging Face · Gradio · small BERT models** &nbsp;|&nbsp; 2 hours &nbsp;|&nbsp; Master's level

By the end of this lab you will have built **TextLab**, a five-tab web app (sentiment, named entities, fill-the-blank,
zero-shot classification, semantic FAQ search) from small BERT-family models — and you will know what happens inside each
`pipeline()` call. It is also the skeleton of your **final project**.

## Schedule
| Notebook | What you do |
|---|---|
| *(setup)* | `python check_setup.py`, demo of the finished app |
| `01_hf_pipelines` | Hub & licences, four pipelines, **break the model**, zero-shot templates |
| `02_under_the_hood` | tokenizer → tensors → logits, rebuild a pipeline, embeddings & semantic search, masked LM |
| `03_gradio_basics` | `Interface`, `Label`, `HighlightedText`, `Blocks` & tabs, your own interface |
| `04_textlab_app` | write 5 functions, self-test, launch the app, export `textlab_app.py` |
|take-home assignment |

Take-home: `notebooks/05_homework_starter.ipynb` + `assignment/ASSIGNMENT.md`. How this feeds your final project: `assignment/FINAL_PROJECT_BRIDGE.md`.

## Quick start (do this *before* the lab, on good Wi-Fi)
```bash
python -m venv .venv && source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python prefetch_models.py                                 # downloads ~1.2 GB of models once
python check_setup.py                                     # must end with "All good"
jupyter lab
```
**No local install?** Use Google Colab: upload the `notebooks/` and `data/` folders, run the commented `!pip install` line at the top of each notebook,
and restart the runtime once. CPU is enough for everything in this lab.

## How the notebooks work
* Cells marked **TODO n** are yours. Cells with `assert` are **self-checks** — a green ✅ means you are right.
* Work in order; every notebook ends with a *Checkpoint* that tells you what you should be able to explain.
* Stuck for more than 5 minutes? Ask a neighbour, then the instructor. Finished early? Do the ⭐ bonus cells.

## Folder map
```
notebooks/     01–04 for the lab, 05 take-home
data/          mini_reviews.csv (48 labelled reviews, used in the take-home)
assignment/    ASSIGNMENT.md, FINAL_PROJECT_BRIDGE.md
check_setup.py, prefetch_models.py, requirements.txt
```

## Troubleshooting
| Symptom | Fix |
|---|---|
| `Port 7860 is in use` / old app still running | run `gr.close_all()` in a cell, or restart the kernel |
| Very slow first run | the model is downloading (≈250 MB each); later runs are instant |
| `ModuleNotFoundError` | the notebook kernel is not your venv: `python -m ipykernel install --user --name lab1` then pick it in Jupyter |
| `Passed CPU tensor to MPS op` (Mac) | pass `device=-1` to `pipeline(...)`, or `export PYTORCH_ENABLE_MPS_FALLBACK=1` |
| `OSError: ... couldn't connect to huggingface.co` | offline: models must be pre-downloaded, then `export HF_HUB_OFFLINE=1` |
| Colab: gradio link does not appear | use `app.launch(share=True)` |

## 📸 Captures d'écran et explications

### 1. Analyse de sentiment (Onglet Sentiment)
![Onglet Sentiment](sentiment.png)
**Explication :** L'onglet Sentiment utilise le modèle `distilbert-base-uncased-finetuned-sst-2-english`. Ici, la phrase "Excellent rapport qualité-prix !" est classée comme **POSITIF** avec un score de confiance de **100 %**. On peut voir que le modèle est très confiant sur des tournures simples et directes. En revanche, il sera moins fiable sur des phrases complexes ou ironiques.

### 2. Reconnaissance d'entités nommées (Onglet Entités)
![Onglet Entités](entites.png)
**Explication :** L'onglet Entités utilise `dslim/distilbert-NER` pour identifier les entités dans un texte. Ici, "Angela Merkel" est reconnue comme une **PER** (Personne), "Google" comme une **ORG** (Organisation) et "Zurich" comme une **LOC** (Lieu). Le modèle est capable de généraliser même avec une phrase en anglais, bien qu'il ait été entraîné sur des données de langues spécifiques.

### 3. Remplissage de texte (Onglet Remplissez le champ vide)
![Onglet Fill-mask](fillmask.png)
**Explication :** Cet onglet utilise `distilbert-base-uncased` pour prédire le mot manquant dans une phrase. La phrase "Paris is the [MASK] of France." génère le mot **"majuscule"** avec 98 % de confiance. C'est un exemple intéressant car il montre les limites d'un modèle entraîné sur l'anglais : le modèle a appris que "capitale" est un concept fréquent, mais il produit une réponse étrange (majuscule) car il n'a pas été exposé à la phrase exacte dans son corpus.

### 4. Classification zero-shot (Onglet Zero-shot)
![Onglet Zero-shot](zeroshot.png)
**Explication :** Le zero-shot permet de classer un texte dans des catégories que le modèle n'a jamais vues explicitement. Ici, la phrase "My parcel never arrived" est classée comme **Expédition** (67 %), **facturation** (21 %) et **rapport de bug** (13 %). Le modèle utilise une approche de type NLI (Natural Language Inference) pour évaluer la probabilité que le texte appartienne à chaque catégorie.

### 5. Analyse par tag et recherche sémantique (Notebook 05)
![Analyse par tag](accuracy.png)
**Explication :** Cette capture du Notebook 05 montre les résultats de l'évaluation du modèle A par tag. On voit que le modèle est parfait sur les tags `easy`, `negation` et `mixed` (1.000), mais s'effondre sur `sarcasm` (0.500) et `slang` (0.667). Cette analyse met en évidence une hétérogénéité importante des performances.

### 6. Matrice de confusion (Notebook 05)
![Matrice de confusion](matrice.png)
**Explication :** La matrice de confusion montre que le modèle A a un biais léger et symétrique (2 faux positifs, 3 faux négatifs). Il n'y a donc pas de classe systématiquement privilégiée, mais une légère tendance à sur-prédire POSITIVE sur les cas ambigus.

### 7. Attention (Notebook 02 - Bonus)
![Attention Heatmap](heatmap.png)
**Explication :** Cette heatmap montre l'attention d'une tête de couche (layer 3, head 0) sur la phrase "The animal didn't cross the street because it was too tired". On observe que le token `[CLS]` s'occupe de la globalité de la phrase, tandis que le mot `it` porte son attention sur `the animal`. Cela illustre le mécanisme d'auto-attention (self-attention) qui permet au modèle de comprendre le contexte des mots.

### 8. Résultats des TODOs (Notebooks)
![TODO 1](accuracy_todo1.png)
![TODO 4](token_stats.png)
![TODO 7](gradio_todo7.png)
**Explication :** Ces captures montrent que les différents TODOs (1, 4, 7) ont bien été complétés et que les self-checks passent avec succès (✅). Les notebooks ont été sauvegardés avec les outputs visibles.



