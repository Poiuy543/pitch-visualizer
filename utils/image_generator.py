from diffusers import StableDiffusionPipeline
import torch
import uuid
import os

# Load model once (VERY IMPORTANT)
model_id = "runwayml/stable-diffusion-v1-5"

pipe = StableDiffusionPipeline.from_pretrained(
    model_id,
    torch_dtype=torch.float32
)

# Use GPU if available
device = "cuda" if torch.cuda.is_available() else "cpu"
pipe = pipe.to(device)

def generate_image(prompt):
    image = pipe(prompt).images[0]

    # Ensure directory exists
    os.makedirs("static/images", exist_ok=True)

    filename = f"{uuid.uuid4().hex}.png"
    filepath = f"static/images/{filename}"

    image.save(filepath)

    return filepath