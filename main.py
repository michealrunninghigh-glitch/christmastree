import os
line = "I've held 300 lights, 47 ornaments and a star on my front since December 1st; my back got one sad bauble and the wall — guess which side made the Christmas card."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
