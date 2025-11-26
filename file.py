import csv
import os

while True:
    print("\n CSV FILE HANDLING ")
    print("1. Create File")
    print("2. Write Data")
    print("3. Read Data")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        continue


    if choice == 1:
        try:
            filename = input("Enter file name (with .csv): ")

            if not os.path.exists(filename):
                with open(filename, "w", newline='') as f:
                    writer = csv.writer(f)
                print("CSV file created successfully!")
            else:
                print("File already exists!")

        except Exception as e:
            print("Error while creating file:", e)


    elif choice == 2:
        try:
            filename = input("Enter existing file name: ")

            if os.path.exists(filename):
                with open(filename, "w", newline='') as f:
                    writer = csv.writer(f)

                    n = int(input("How many rows to write? "))

                    for i in range(n):
                        row = input(f"Enter row {i+1} values (comma-separated): ").split(",")
                        writer.writerow(row)

                print("Data written successfully!")
            else:
                print("File does not exist!")

        except ValueError:
            print("Enter a valid number of rows!")
        except Exception as e:
            print("Error while writing to file:", e)


    elif choice == 3:
        try:
            filename = input("Enter file name to read: ")

            if os.path.exists(filename):
                with open(filename, "r") as f:
                    reader = csv.reader(f)
                    print("\n FILE CONTENT ")
                    for row in reader:
                        print(row)
            else:
                print("File not found!")

        except Exception as e:
            print("Error while reading file:", e)

    elif choice == 4:
        print("Exiting program... ")
        break

    else:
        print("Invalid choice! Please try again.")
