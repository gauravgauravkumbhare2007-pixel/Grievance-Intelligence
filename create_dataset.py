import csv
import os

complaints = [
    ["C001", "Water", "Betul", "Ward 1", "Water supply is not available", "Open"],
    ["C002", "Water", "Betul", "Ward 1", "No water supply for three days", "Open"],
    ["C003", "Water", "Betul", "Ward 1", "Water pipeline leakage", "Pending"],
    ["C004", "Electricity", "Bhopal", "Ward 2", "Frequent power cuts", "Open"],
    ["C005", "Electricity", "Bhopal", "Ward 2", "Electricity supply interrupted", "Open"],
    ["C006", "Road", "Betul", "Ward 3", "Road is damaged", "Pending"],
    ["C007", "Road", "Betul", "Ward 3", "Road repair is required", "Open"],
    ["C008", "Water", "Bhopal", "Ward 4", "Dirty water is coming", "Open"],
    ["C009", "Water", "Bhopal", "Ward 4", "Drinking water is dirty", "Pending"],
    ["C010", "Sanitation", "Betul", "Ward 5", "Garbage is not collected", "Open"],
    ["C011", "Sanitation", "Betul", "Ward 5", "Garbage collection is irregular", "Open"],
    ["C012", "Electricity", "Betul", "Ward 6", "Street lights are not working", "Pending"],
    ["C013", "Electricity", "Betul", "Ward 6", "Street lights are off", "Open"],
    ["C014", "Road", "Bhopal", "Ward 7", "Large potholes on road", "Open"],
    ["C015", "Road", "Bhopal", "Ward 7", "Road has many potholes", "Pending"],
    ["C016", "Water", "Betul", "Ward 1", "Water supply stopped again", "Open"],
    ["C017", "Sanitation", "Bhopal", "Ward 8", "Drainage blockage", "Open"],
    ["C018", "Sanitation", "Bhopal", "Ward 8", "Drain is blocked", "Pending"],
    ["C019", "Electricity", "Bhopal", "Ward 2", "Power cuts every day", "Open"],
    ["C020", "Road", "Betul", "Ward 3", "Damaged road not repaired", "Open"],
    ["C021", "Water", "Bhopal", "Ward 4", "Dirty drinking water supply", "Open"],
    ["C022", "Sanitation", "Betul", "Ward 5", "Waste is lying on road", "Pending"],
    ["C023", "Electricity", "Betul", "Ward 6", "Street light problem", "Open"],
    ["C024", "Road", "Bhopal", "Ward 7", "Road repair not completed", "Pending"],
    ["C025", "Water", "Betul", "Ward 1", "Water supply is irregular", "Open"],
    ["C026", "Sanitation", "Bhopal", "Ward 8", "Drainage water overflowing", "Open"],
    ["C027", "Electricity", "Bhopal", "Ward 2", "Power supply is unstable", "Pending"],
    ["C028", "Road", "Betul", "Ward 3", "Road condition is poor", "Open"],
    ["C029", "Water", "Bhopal", "Ward 4", "Water quality is poor", "Open"],
    ["C030", "Sanitation", "Betul", "Ward 5", "Garbage not removed", "Open"]
]

os.makedirs("data", exist_ok=True)

with open("data/complaints.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "complaint_id",
        "department",
        "district",
        "location",
        "complaint_text",
        "status"
    ])

    writer.writerows(complaints)

print("Dataset created successfully!")
print("Total complaints:", len(complaints))
print("File saved in data/complaints.csv")