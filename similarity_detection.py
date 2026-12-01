import csv
import re
from difflib import SequenceMatcher

# Read complaints dataset
with open("data/complaints.csv", "r", encoding="utf-8") as file:
    complaints = list(csv.DictReader(file))

def similarity(text1, text2):
    words1 = set(re.findall(r"\w+", text1.lower()))
    words2 = set(re.findall(r"\w+", text2.lower()))

    if not words1 or not words2:
        return 0

    score = len(words1 & words2) / len(words1 | words2)
    return score

print("\n===== SIMILAR COMPLAINT DETECTION =====")

found = 0

for i in range(len(complaints)):
    for j in range(i + 1, len(complaints)):

        c1 = complaints[i]
        c2 = complaints[j]

        if (c1["department"] == c2["department"]
                and c1["district"] == c2["district"]
                and c1["location"] == c2["location"]):

            score = similarity(
                c1["complaint_text"],
                c2["complaint_text"]
            )

            if score >= 0.20:
                found += 1

                print("\nSimilar Complaint Found!")
                print("Complaint 1:", c1["complaint_text"])
                print("Complaint 2:", c2["complaint_text"])
                print("Similarity:", round(score * 100, 2), "%")
                print("Location:", c1["location"])

print("\nTotal Similar Pairs:", found)
print("Analysis Completed!")