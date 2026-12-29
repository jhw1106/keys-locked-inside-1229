"""One sentence, in the keys' own voice."""
import os

SENTENCE = (
    "In our defense, after three years hanging by the door next to the "
    "spare batteries and expired coupons, we assumed we lived here now "
    "and let ourselves in."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
print(len(SENTENCE), SENTENCE)
