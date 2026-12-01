"""TextLab — exported from Lab 1 (Notebook 4).  Run:  python textlab_app.py"""
import warnings; warnings.filterwarnings("ignore")
from functools import lru_cache
import torch, gradio as gr
from transformers import pipeline, AutoTokenizer, AutoModel
import os
import re
import tempfile

DEVICE = 0 if torch.cuda.is_available() else -1
SENT_MODEL = "distilbert/distilbert-base-uncased-finetuned-sst-2-english"
NER_MODEL  = "dslim/distilbert-NER"
FILL_MODEL = "distilbert/distilbert-base-uncased"
ZS_MODEL   = "typeform/distilbert-base-uncased-mnli"
EMB_MODEL  = "sentence-transformers/all-MiniLM-L6-v2"
FAQ = ["You can reset your password from the login page by clicking 'Forgot password'.", 'Our office is open Monday to Friday from 9am to 5pm.', 'Refunds are issued to the original payment method within 5 working days.', 'To change your delivery address, edit it in your account settings before the order ships.', 'We offer student discounts with a valid university email address.', 'The mobile app is available for both iOS and Android.', 'Contact support by email or through the chat widget in the bottom corner.', 'Your subscription renews automatically at the end of each billing period.']


@lru_cache(maxsize=None)
def get_pipe(task, model, **kwargs):
    return pipeline(task, model=model, device=DEVICE, **kwargs)


@lru_cache(maxsize=None)
def _embedder():
    return AutoTokenizer.from_pretrained(EMB_MODEL), AutoModel.from_pretrained(EMB_MODEL).eval()


def embed(texts):
    """texts -> (n, 384) tensor of unit-length sentence embeddings (same as Notebook 2)."""
    tok, model = _embedder()
    batch = tok(texts, padding=True, truncation=True, return_tensors="pt")
    with torch.no_grad():
        hidden = model(**batch).last_hidden_state
    mask = batch["attention_mask"].unsqueeze(-1)
    return torch.nn.functional.normalize((hidden * mask).sum(1) / mask.sum(1), dim=-1)


def analyze_sentiment(text):
    """Retourne {'POSITIVE': p, 'NEGATIVE': 1-p} pour un texte donné."""
    if not text.strip():
        raise gr.Error("Please enter some text.")
    scores = get_pipe("sentiment-analysis", SENT_MODEL)(text, top_k=None)
    return {s["label"]: s["score"] for s in scores}


def extract_entities(text):
    """Retourne le texte avec les entités nommées et leurs positions (start, end)."""
    if not text.strip():
        raise gr.Error("Please enter some text.")
    entities = get_pipe("token-classification", NER_MODEL, aggregation_strategy="simple")(text)
    return {
        "text": text,
        "entities": [
            {"entity": e["entity_group"], "start": int(e["start"]), "end": int(e["end"])}
            for e in entities
        ],
    }


def fill_mask(text, k=5):
    """Prédit les mots manquants pour un texte contenant le token [MASK]."""
    if not text.strip():
        raise gr.Error("Please enter some text.")
    fill = get_pipe("fill-mask", FILL_MODEL)
    mask = fill.tokenizer.mask_token
    if mask not in text:
        raise gr.Error(f"Your sentence must contain the mask token '{mask}'.")
    k = max(1, min(10, int(k)))
    results = fill(text, top_k=k)
    return {r["token_str"]: float(r["score"]) for r in results}


def zero_shot(text, labels_csv):
    """Classifie un texte parmi des labels fournis par l'utilisateur (séparés par des virgules)."""
    if not text.strip():
        raise gr.Error("Please enter some text.")
    labels = [l.strip() for l in labels_csv.split(",") if l.strip()]
    if len(labels) < 2:
        raise gr.Error("Please provide at least 2 labels, separated by commas.")
    out = get_pipe("zero-shot-classification", ZS_MODEL)(
        text, candidate_labels=labels
    )
    return dict(zip(out["labels"], out["scores"]))


def search_faq(query, k=3):
    """Cherche les k réponses FAQ les plus proches sémantiquement de la question."""
    if not query.strip():
        raise gr.Error("Please enter a question.")
    k = max(1, min(5, int(k)))
    q = embed([query])
    c = embed(FAQ)
    scores = (q @ c.T)[0]
    top = scores.topk(k)
    return [[i + 1, FAQ[int(idx)], round(float(sc), 3)]
            for i, (sc, idx) in enumerate(zip(top.values, top.indices))]


def semantic_search_document(file_path, query, top_k=3):
    """
    Découpe un fichier .txt en chunks de phrases et retourne les top_k passages 
    les plus proches sémantiquement de la requête.
    """
    if not file_path or not os.path.exists(file_path):
        raise gr.Error("Please upload a valid .txt file.")
    if not query or not query.strip():
        raise gr.Error("Please enter a question.")
    
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
        
    if len(text.strip()) < 20:
        raise gr.Error("The file is too short (minimum 20 characters).")
        
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    chunks = []
    current = ""
    for s in sentences:
        if len(current) + len(s) < 300:
            current += s + " "
        else:
            if current.strip():
                chunks.append(current.strip())
            current = s + " "
    if current.strip():
        chunks.append(current.strip())
        
    if not chunks:
        raise gr.Error("Could not extract any text chunks from the file.")
        
    k = max(1, min(5, int(top_k)))
    q = embed([query])
    c = embed(chunks)
    scores = (q @ c.T)[0]
    top = scores.topk(min(k, len(chunks)))
    
    return [[i + 1, chunks[int(idx)], round(float(sc), 3)]
            for i, (sc, idx) in enumerate(zip(top.values, top.indices))]


def build_app():
    with gr.Blocks(title="TextLab") as app:
        gr.Markdown("# 🧪 TextLab — SYLVAIN KABANGE MBUYA\nFive NLP tasks powered by small BERT-family models from the Hugging Face Hub.")

        with gr.Tab("Sentiment"):
            t1 = gr.Textbox(lines=4, label="Review")
            o1 = gr.Label(num_top_classes=2, label="Sentiment")
            gr.Button("Analyze", variant="primary").click(analyze_sentiment, t1, o1)
            gr.Examples(["Great value for money!", "The battery died after a week."], inputs=t1)

        with gr.Tab("Entities"):
            t2 = gr.Textbox(lines=4, label="Text")
            o2 = gr.HighlightedText(label="Entities")
            gr.Button("Find entities", variant="primary").click(extract_entities, t2, o2)
            gr.Examples(["Angela Merkel visited the Google office in Zurich last Tuesday."], inputs=t2)

        with gr.Tab("Fill the blank"):
            t3 = gr.Textbox(value="Paris is the [MASK] of France.", label="Sentence with [MASK]")
            k3 = gr.Slider(1, 10, value=5, step=1, label="Guesses")
            o3 = gr.Label(label="Predictions")
            gr.Button("Predict", variant="primary").click(fill_mask, [t3, k3], o3)

        with gr.Tab("Zero-shot"):
            t4 = gr.Textbox(lines=3, label="Text")
            l4 = gr.Textbox(value="billing, bug report, shipping", label="Your labels (comma-separated)")
            o4 = gr.Label(label="Scores")
            gr.Button("Classify", variant="primary").click(zero_shot, [t4, l4], o4)
            gr.Examples([["My parcel never arrived", "billing, bug report, shipping"]], inputs=[t4, l4])

        with gr.Tab("FAQ search"):
            t5 = gr.Textbox(label="Ask a question")
            k5 = gr.Slider(1, 5, value=3, step=1, label="Results")
            o5 = gr.Dataframe(headers=["#", "Answer", "Similarity"], label="Best matches")
            gr.Button("Search", variant="primary").click(search_faq, [t5, k5], o5)
            gr.Examples(["When will I get my money back?", "Is there a cheaper plan for students?"], inputs=t5)

        # --- NOUVELLE EXTENSION : SEMANTIC SEARCH ---
        with gr.Tab("Semantic Search"):
            file_in = gr.File(label="Upload a .txt file", file_types=[".txt"])
            query_in = gr.Textbox(label="Ask a question about the document")
            k_in = gr.Slider(1, 5, value=3, step=1, label="Number of passages")
            out_sem = gr.Dataframe(headers=["#", "Passage", "Similarity"], label="Best matches")
            gr.Button("Search document", variant="primary").click(
                semantic_search_document, [file_in, query_in, k_in], out_sem
            )
    return app


if __name__ == "__main__":
    build_app().launch()