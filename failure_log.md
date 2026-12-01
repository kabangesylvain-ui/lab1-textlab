## 🐛 Failure Log

| Input | What happened | Root cause | Fix or decision |
| :--- | :--- | :--- | :--- |
| **Texte vide** (clic sur "Analyser" sans rien écrire) | L'application a levé une erreur `gr.Error` rouge dans l'UI. | **UI** et **code** (pas de vérification de la saisie). | Ajout d'un `if not text.strip(): raise gr.Error(...)` dans la fonction. |
| **Fichier `.txt` vide** uploadé dans Semantic Search | L'application a renvoyé "The file is too short" au lieu de planter. | **Code** (pas de vérification de la longueur minimale). | Ajout d'une vérification `if len(text.strip()) < 20: raise gr.Error(...)`. |
| **Phrase sans `[MASK]`** dans Fill the blank | L'application a renvoyé une erreur "Your sentence must contain the mask token". | **Code / Tokenisation** (le tokenizer ne trouvait pas le token spécial). | Ajout d'une vérification `if mask not in text` avant d'appeler le pipeline. |
| **Un seul label** dans Zero-shot (ex: "billing") | L'application a levé une erreur "Please provide at least 2 labels". | **Code / UI** (le pipeline zero-shot a besoin de 2 labels). | Ajout d'un `if len(labels) < 2: raise gr.Error(...)`. |
| **Texte en français** dans le modèle anglais de Sentiment | Le modèle a prédit POSITIVE avec une confiance de 0.62, alors qu'en anglais il aurait été à 0.99. | **Modèle** (DistilBERT-SST-2 est entraîné uniquement sur de l'anglais). | **Décision** : avertir l'utilisateur dans l'UI que le modèle est monolingue anglais, ou utiliser un modèle multilingue. |