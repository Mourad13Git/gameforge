
import os

# 🔥 Forcer Hugging Face et PyTorch à utiliser D:
os.environ["HF_HOME"] = "D:/hf_cache"
os.environ["TRANSFORMERS_CACHE"] = "D:/hf_cache"
os.environ["HF_DATASETS_CACHE"] = "D:/hf_cache"
os.environ["TORCH_HOME"] = "D:/hf_cache"

# Vérification console
print(f"💾 Hugging Face cache redirigé vers : {os.environ['HF_HOME']}")


from transformers import pipeline
from diffusers import StableDiffusionPipeline
import torch

# Génération de texte avec un modèle Hugging Face
def generate_text(prompt: str) -> str:
    generator = pipeline("text-generation", model="gpt2")
    response = generator(prompt, max_length=150, num_return_sequences=1)
    return response[0]["generated_text"]

# Génération d’image avec Stable Diffusion
def generate_image(prompt: str, output_path: str):
    model_id = "runwayml/stable-diffusion-v1-5"
    pipe = StableDiffusionPipeline.from_pretrained(model_id, torch_dtype=torch.float16)
    pipe = pipe.to("cuda" if torch.cuda.is_available() else "cpu")
    image = pipe(prompt).images[0]
    image.save(output_path)
