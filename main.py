import hashlib
import os

LINE = (
    "Chicken thighs, butter, lemon: sear skin-down undisturbed 12 min "
    "for shattering skin, baste in foaming nutty brown butter, squeeze "
    "over charred lemon halves."
)

assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE
assert len(LINE.encode()) == 157
digest = hashlib.sha256(LINE.encode()).hexdigest()
assert digest == "2e1ffdc5c28339199f2034d87a48801169a8e3546eb471299f72ca424719855a"

out = "/output" if os.path.isdir("/output") else "."
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
print(len(LINE))
