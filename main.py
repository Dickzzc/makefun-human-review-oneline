# Funniest One-Line Review of Being Human — writes one product-style review (<=25 words, star rating last) to entry.txt
import os
SENTENCE = "Great graphics and free will, but the battery dies by noon, every update is just back pain, and there is no pause button. ★★☆☆☆"
assert 1 <= len(SENTENCE) <= 180
path = os.environ.get("MAKEFUN_OUTPUT_DIR","output")+"/entry.txt"
os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
f = open(path, "w", encoding="utf-8"); f.write(SENTENCE); f.close()
os.chmod(path, 0o644)
print(SENTENCE)
