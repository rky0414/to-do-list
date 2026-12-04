with open("quest_penalty_to_do.html", "r", encoding="utf-8") as f:
    html = f.read()

with open("quest_penalty_to_do.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Ready:", len(html))