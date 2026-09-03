from collections import Counter
from datetime import datetime

# Read log file
import os
def analyze_logs():

    if not os.path.exists("server.log"):
        print("Error: server.log file not found!")
        return [], 0, 0, 0, ("No Errors Found", 0)

    print("Reading:", os.path.abspath("server.log"))

    with open("server.log", "r") as file:
        logs = file.readlines()

    print("Total lines:", len(logs))

    info = 0
    warning = 0
    error = 0
    error_list = []

    for log in logs:
        if "INFO" in log:
            info += 1

        elif "WARNING" in log:
            warning += 1

        elif "ERROR" in log:
            error += 1
            parts = log.split("ERROR")
            if len(parts) > 1:
                message = parts[1].strip()
                error_list.append(message)

    counter = Counter(error_list)

    if counter:
        most_common = counter.most_common(1)[0]
    else:
        most_common = ("No Errors Found", 0)

    return logs, info, warning, error, most_common



# ---------------- FUNCTIONS ----------------

def show_summary():
    logs, info, warning, error, most_common = analyze_logs()
    print("\n===== LOG SUMMARY =====")
    print("INFO :", info)
    print("WARNING :", warning)
    print("ERROR :", error)


def show_errors():
    logs, info, warning, error, most_common = analyze_logs()
    print("\n===== ERROR MESSAGES =====")
    for log in logs:
        if "ERROR" in log:
            print(log.strip())


def show_most_frequent_error():
    logs, info, warning, error, most_common = analyze_logs()

    print("\n===== MOST FREQUENT ERROR =====")
    print(most_common[0])
    print("Occurred :", most_common[1], "times")


def generate_report():
    logs, info, warning, error, most_common = analyze_logs()
    with open("report.txt", "w") as report:
        report.write("===== LOG REPORT =====\n\n")
        report.write(f"INFO : {info}\n")
        report.write(f"WARNING : {warning}\n")
        report.write(f"ERROR : {error}\n\n")

        report.write("===== MOST FREQUENT ERROR =====\n")
        report.write(f"{most_common[0]}\n")
        report.write(f"Occurred : {most_common[1]} times\n")

    print("\nReport generated successfully!")


def search_logs():
    logs, info, warning, error, most_common = analyze_logs()
    keyword = input("\nEnter keyword to search: ")

    current_time = datetime.now()

    with open("search_history.txt", "a") as history:
        history.write(f"{current_time} --> {keyword}\n")

    found = False

    print("\n===== SEARCH RESULTS =====")

    for log in logs:
        if keyword.lower() in log.lower():
            print(log.strip())
            found = True

    if not found:
        print("No matching log found.")


# ---------------- MENU ----------------

def main():
    while True:
        print("\n==============================")
        print("      LOG FILE ANALYZER")
        print("==============================")
        print("1. View Log Summary")
        print("2. View Error Messages")
        print("3. View Most Frequent Error")
        print("4. Generate Report")
        print("5. Search Logs")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_summary()

        elif choice == "2":
            show_errors()

        elif choice == "3":
            show_most_frequent_error()

        elif choice == "4":
            generate_report()

        elif choice == "5":
            search_logs()

        elif choice == "6":
            print("\nThank you for using Log File Analyzer!")
            break

        else:
            print("\nInvalid Choice! Try Again.")


if __name__ == "__main__":
    main()

