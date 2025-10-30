from diffusers import StableDiffusionPipeline
import torch

# Initialisation du modèle Stable Diffusion
pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5", torch_dtype=torch.float16
)
pipe = pipe.to("cuda") if torch.cuda.is_available() else pipe.to("cpu")

def generate_image(prompt: str, num_inference_steps=30, guidance_scale=7.5, output_path="output.png"):
    """
    Génère une image à partir d'un prompt et sauvegarde localement.
    """
    image = pipe(prompt, num_inference_steps=num_inference_steps, guidance_scale=guidance_scale).images[0]
    image.save(output_path)
    return output_path
