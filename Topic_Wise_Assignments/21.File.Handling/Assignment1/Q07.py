with open("story.txt", "r", encoding="utf-8") as file:
    words = (file.read().split())

print("Total words:", len(words))