import os
first = "{subject}, eye level, soft side daylight, plain backdrop, "
second = "one droplet hanging from its lowest edge"
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(first + second + "\n" + second)
