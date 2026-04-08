# Pitch Visualizer: From Words to Storyboard

# Project Overview

The Pitch Visualizer is a simple web application that converts a short story or narrative into a visual storyboard.

Instead of manually creating slides or visuals, a user can just paste a paragraph, and the system automatically:
- Breaks it into meaningful scenes  
- Enhances each scene into a descriptive prompt  
- Generates an image for each scene  
- Displays everything as a storyboard  

The goal of this project is to reduce the effort required to turn ideas into visual presentations.

---------------------------------------------

# Features

- Accepts a paragraph (3–5 sentences)
- Automatically splits text into scenes using NLP
- Generates detailed prompts for better visuals
- Creates images using Stable Diffusion (Diffusers)
- Displays output as a storyboard with captions
- Loading animation while images are being generated
- Clean and simple UI

-------------------------------------------------

# Tech Stack

- **Backend:** Flask  
- **Frontend:** HTML, CSS, JavaScript  
- **NLP:** NLTK (for sentence segmentation)  
- **Image Generation:** Hugging Face Diffusers (Stable Diffusion)  
- **Language:** Python  

------------------------------------------------

# How It Works

The system follows a simple pipeline:

1. User enters a short story  
2. The text is split into individual sentences (scenes)  
3. Each sentence is converted into a detailed visual prompt  
4. The prompt is passed to the image generation model  
5. Images are generated and saved locally  
6. The storyboard is displayed in sequence  

---------------------------------------------

# Example Input
A young entrepreneur walked into a meeting feeling nervous but determined.
She presented her innovative app idea to a group of investors in a modern office.

------------------------------------------------

# Setup Instructions

# 1. Clone the Repository
git clone <your-repo-link>
cd pitch-visualizer

# 2. Install Dependencies
pip install -r requirements.txt

# 3. Run the Application
python app.py

# 4. Open in Browser
http://127.0.0.1:5000

-------------------------------------------------

# Notes

1. The first run may take time because the Stable Diffusion model needs to load.
2. Image generation can be slow on CPU.
3. If you have a GPU, the performance will be faster.

----------------------------------------------

# Design Choices

# 1. Sentence-Based Segmentation
I used sentence tokenization (NLTK) to break the story into scenes.
This keeps the storyboard structured and easy to understand.

# 2. Prompt Engineering
Instead of using raw sentences, I enhanced them by adding:
lighting
environment
cinematic style
quality keywords
This improves image quality significantly.

# 3. Local Image Generation
I used Stable Diffusion through Diffusers to:
- avoid API limits
- make the system fully offline
- keep everything controllable

# 4. UI & Experience
- Added loading animation to show progress
- Simple and clean interface

-----------------------------------------------

# Conclusion

This project demonstrates how AI can be used to convert simple text into visual storytelling.
It combines NLP, prompt engineering, and generative models into one seamless workflow.

-----------------------------------------------

# Author
- Arjun Barman