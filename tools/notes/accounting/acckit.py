"""Small helpers for the accounting notes."""
import re
from biokit import *
import biokit
SKY, W0, SOFT, RED = '#1f6fa8', '#ffffff', '#f6fbf6', '#a3201a'
def head(name, slug, title, what, lead, nx):
    import os
    ns = re.sub(r'[^a-z0-9]+', '-', nx.lower().replace("'", '')).strip('-'); ok = os.path.exists(f'tools/notes/accounting/{ns}.py')
    return (name, slug, title + ', with 45 questions', f'{what}, in very simple English for JAMB, WAEC and NECO Accounting. With drawings, worked examples and 45 Easy, Medium and Hard questions with explanations.', lead, f'<a href="/learn/accounting/{ns + "/" if ok else ""}">Next: {nx if ok else "choose another topic"}</a>', ' in the style of JAMB and WAEC')
from kit import body
