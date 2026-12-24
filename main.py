import os
FIRST = "{subject}, eye level, left daylight, cream wall, "
SECOND = "one curl of peeling paint showing pale green at its left edge"
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
open(os.path.join(out, "entry.txt"), "w", encoding="utf-8").write(FIRST + SECOND + "\n" + "one curl of peeling paint")
