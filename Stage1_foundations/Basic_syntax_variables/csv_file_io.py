import csv

with open("sample.csv", "w", newline='') as csvfile:
    #writer = csv.writer(file_name)
    writer = csv.writer(csvfile)
    writer.writerow(["Name", "Age", "City"])
    writer.writerow(["Alice", 30, "New York"])
    writer.writerow(["Bob", 25, "Los Angeles"])
    writer.writerow(["Charlie", 35, "Chicago"])

with open("sample.csv", "r") as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        print(row)

print("\nUsing DictReader:\n")
with open("sample.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row["Name"], row["Age"], row["City"])