import re

def normalize_text(text):
    text = text.lower()

    text = re.sub('', ' ',  text)