import re

def core(text, n=300):
    """El OA sin ejemplos; si el corte queda colgando ("con", "a", "mediante"), conserva el inicio de la lista."""
    s = re.split(r',? (?:por ejemplo|tales como|como:)|: ', text)[0].strip().rstrip('.,;')
    if len(s) < 40 or re.search(r'\b(con|a|de|en|del|mediante|para|como)$', s):
        s = text if len(text) <= n else text[:text.rfind(';', 0, n)] + '…'
    return s.rstrip('.,; ')

