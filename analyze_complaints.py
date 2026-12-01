import csv
from collections import Counter

file_path = "data/complaints.csv"

with open(file_path, "r", encoding="utf-8") as file:
    complaints = list(csv.DictReader(file))

print("\n===== GRIEVANCE ROOT CAUSE INTELLIGENCE =====")

print("\nTotal Complaints:", len(complaints))

# Count complaints by department and location
groups = Counter(
    (c["department"], c["district"], c["location"])
    for c in complaints
)

print("\n===== REPEATED COMPLAINTS =====")

for (department, district, location), count in groups.items():

    if count >= 2:
        print("\nDepartment:", department)
        print("District:", district)
        print("Location:", location)
        print("Repeated Complaints:", count)

        if department == "Water":
            print("Possible Root Cause: Water supply or pipeline issue")
            print("Suggested Action: Inspect pipeline and water supply")

        elif department == "Electricity":
            print("Possible Root Cause: Power supply or street light issue")
            print("Suggested Action: Inspect electrical infrastructure")

        elif department == "Road":
            print("Possible Root Cause: Poor road maintenance")
            print("Suggested Action: Inspect and repair damaged roads")

        elif department == "Sanitation":
            print("Possible Root Cause: Irregular waste or drainage management")
            print("Suggested Action: Improve cleaning and drainage schedules")

print("\n===== ANALYSIS COMPLETED =====")