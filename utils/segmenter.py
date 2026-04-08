import nltk
nltk.download('punkt')

def segment_text(text):
    from nltk.tokenize import sent_tokenize

    sentences = sent_tokenize(text)

    # Ensure at least 3 scenes
    if len(sentences) < 3:
        return sentences

    return sentences[:5]