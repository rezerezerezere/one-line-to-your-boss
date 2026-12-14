# One line to your boss you'd never send.
import os
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "line.txt")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
line = open(src).read().strip()
assert len(line) <= 200
open(os.path.join(out, "line.txt"), "w").write(line + "\n")
print(line)
