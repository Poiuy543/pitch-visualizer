def generate_prompt(sentence, style="cinematic digital art"):
    prompt = f"""
    {sentence},

    ultra detailed, {style},
    cinematic lighting,
    dramatic composition,
    realistic environment,
    expressive characters,
    high quality, 4k,
    same character, consistent style, same environment tone
    """
    
    return prompt.strip()