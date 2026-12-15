import csv

LIMIT = 30

def needs_update(days):
    return days > LIMIT

def main():
        with open("machines.csv", newline="") as file:
            for row in csv.DictReader(file):
                if needs_update(int(row["days_since_update"])):
                    print(row["name"], "needs updates")

if __name__ == "__main__":
    main()
