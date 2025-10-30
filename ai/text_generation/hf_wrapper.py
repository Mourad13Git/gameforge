from transformers import pipeline

# Initialisation globale du pipeline (texte)
text_generator = pipeline("text-generation", model="gpt2")  # ou autre modèle HF plus adapté

def generate_text(prompt: str, max_length=300) -> str:
    """
    Génère un texte à partir d'un prompt.
    """
    outputs = text_generator(prompt, max_length=max_length, do_sample=True)
    return outputs[0]['generated_text']
