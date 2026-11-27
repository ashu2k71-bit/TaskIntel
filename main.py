import csv
from pathlib import Path
from datetime import date, datetime

FILE = Path(__file__).parent / "tasks.csv"

FIELDS = [
    "task_id",
    "task_name",
    "category",
    "priority",
    "created_date",
    "due_date",
    "status",
    "completion_date"
]

CATEGORIES = ["Academic", "Personal", "Work", "Learning"]
PRIORITIES = ["High", "Medium", "Low"]


def load_tasks():
    if not FILE.exists():
        return []

    with open(FILE, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_tasks(tasks):
    with open(FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(tasks)


def valid_date(value):
    try:
        return datetime.strptime(value, "%Y-%m-%d").date().isoformat()
    except ValueError:
        return None


def add_task(tasks):
    print("\n--- Add New Task ---")

    name = input("Enter task name: ").strip()

    if not name:
        print("Error: Task name cannot be empty.")
        return

    print("Categories:", ", ".join(CATEGORIES))
    category = input("Enter category: ").strip().title()

    if category not in CATEGORIES:
        print("Error: Invalid category.")
        return

    priority = input("Priority (High/Medium/Low): ").strip().title()

    if priority not in PRIORITIES:
        print("Error: Invalid priority.")
        return

    due = valid_date(input("Due date (YYYY-MM-DD): ").strip())

    if due is None:
        print("Error: Invalid date.")
        return

    task_id = max(
        [int(t["task_id"]) for t in tasks],
        default=0
    ) + 1

    task = {
        "task_id": str(task_id),
        "task_name": name,
        "category": category,
        "priority": priority,
        "created_date": date.today().isoformat(),
        "due_date": due,
        "status": "Pending",
        "completion_date": ""
    }

    tasks.append(task)
    save_tasks(tasks)

    print("Task added successfully!")


def find_task(tasks, task_id):
    for task in tasks:
        if str(task["task_id"]) == task_id:
            return task
    return None


def update_task(tasks):
    task_id = input("Enter task ID: ").strip()
    task = find_task(tasks, task_id)

    if task is None:
        print("Error: Task not found.")
        return

    name = input("New task name (Enter to keep): ").strip()
    category = input("New category (Enter to keep): ").strip().title()
    priority = input("New priority (Enter to keep): ").strip().title()
    due = input("New due date (Enter to keep): ").strip()
    status = input("Status (Pending/Completed): ").strip().title()

    if category and category not in CATEGORIES:
        print("Error: Invalid category.")
        return

    if priority and priority not in PRIORITIES:
        print("Error: Invalid priority.")
        return

    if due and valid_date(due) is None:
        print("Error: Invalid date.")
        return

    if status not in ["Pending", "Completed"]:
        print("Error: Invalid status.")
        return

    task["task_name"] = name or task["task_name"]
    task["category"] = category or task["category"]
    task["priority"] = priority or task["priority"]

    if due:
        task["due_date"] = valid_date(due)

    task["status"] = status

    if status == "Completed":
        task["completion_date"] = (
            task["completion_date"] or date.today().isoformat()
        )
    else:
        task["completion_date"] = ""

    save_tasks(tasks)
    print("Task updated successfully!")


def delete_task(tasks):
    task_id = input("Enter task ID to delete: ").strip()
    task = find_task(tasks, task_id)

    if task is None:
        print("Error: Task not found.")
        return

    tasks.remove(task)
    save_tasks(tasks)
    print("Task deleted successfully!")


def display_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    priority_order = {"High": 1, "Medium": 2, "Low": 3}

    ordered = sorted(
        tasks,
        key=lambda t: (
            priority_order[t["priority"]],
            t["due_date"]
        )
    )

    for task in ordered:
        status = task["status"]

        if status == "Pending" and task["due_date"] < date.today().isoformat():
            status = "Overdue"

        print("-" * 45)
        print("Task ID:", task["task_id"])
        print("Task Name:", task["task_name"])
        print("Category:", task["category"])
        print("Priority:", task["priority"])
        print("Created:", task["created_date"])
        print("Due Date:", task["due_date"])
        print("Status:", status)
        print("Completed On:", task["completion_date"] or "-")


def search_task(tasks):
    keyword = input("Enter search keyword: ").strip().lower()

    if not keyword:
        print("Error: Search cannot be empty.")
        return

    results = [
        task for task in tasks
        if keyword in task["task_name"].lower()
        or keyword in task["category"].lower()
        or keyword == str(task["task_id"])
    ]

    display_tasks(results)


def analyze_productivity(tasks):
    import pandas as pd

    if not tasks:
        print("No tasks available for analysis.")
        return

    df = pd.DataFrame(tasks)

    total = len(df)
    completed = df["status"].eq("Completed").sum()
    pending = df["status"].eq("Pending").sum()

    overdue = (
        (df["status"] == "Pending") &
        (df["due_date"] < date.today().isoformat())
    ).sum()

    rate = completed / total * 100

    print("\n--- TASKINTEL PRODUCTIVITY ANALYSIS ---")
    print("Total Tasks:", total)
    print("Completed Tasks:", completed)
    print("Pending Tasks:", pending)
    print("Overdue Tasks:", overdue)
    print(f"Completion Rate: {rate:.2f}%")

    df["is_completed"] = df["status"].eq("Completed")

    print("\nCategory-wise Completion Rate:")
    print(
        (df.groupby("category")["is_completed"].mean() * 100)
        .round(2).to_string()
    )

    print("\nPriority-wise Completion Rate:")
    print(
        (df.groupby("priority")["is_completed"].mean() * 100)
        .round(2).to_string()
    )

    finished = df[df["status"] == "Completed"].copy()

    if finished.empty:
        print("\nNo completed tasks for trend analysis.")
        return

    finished["completion_date"] = pd.to_datetime(
        finished["completion_date"]
    )

    for period, title in [
        ("D", "Daily"),
        ("W", "Weekly"),
        ("M", "Monthly")
    ]:
        print(f"\n{title} Completion Trends:")

        trends = finished.groupby(
            finished["completion_date"].dt.to_period(period)
        ).size()

        print(trends.to_string())


def generate_charts(tasks):
    import pandas as pd
    import matplotlib.pyplot as plt

    if not tasks:
        print("No tasks available for charts.")
        return

    df = pd.DataFrame(tasks)

    folder = Path(__file__).parent / "charts"
    folder.mkdir(exist_ok=True)

    # Chart 1: Task Completion Status
    status = df["status"].value_counts()

    plt.figure(figsize=(7, 5))
    plt.pie(status, labels=status.index,
            autopct="%1.1f%%")
    plt.title("Task Completion Status")
    plt.tight_layout()
    plt.savefig(folder / "completion_status.png")
    plt.close()

    # Chart 2: Category-wise Completion Rate
    df["completed"] = df["status"].eq("Completed")

    category = df.groupby("category")["completed"].mean() * 100

    plt.figure(figsize=(8, 5))
    category.plot(kind="bar", color="steelblue")
    plt.title("Category-wise Completion Rate")
    plt.xlabel("Category")
    plt.ylabel("Completion Rate (%)")
    plt.ylim(0, 100)
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(folder / "category_analysis.png")
    plt.close()

    # Chart 3: Daily Completion Trend
    finished = df[df["status"] == "Completed"].copy()

    if not finished.empty:
        finished["completion_date"] = pd.to_datetime(
            finished["completion_date"]
        )

        trend = finished.groupby("completion_date").size()

        plt.figure(figsize=(9, 5))
        trend.plot(kind="line", marker="o")
        plt.title("Daily Task Completion Trend")
        plt.xlabel("Date")
        plt.ylabel("Completed Tasks")
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.savefig(folder / "completion_trend.png")
        plt.close()
    else:
        print("No completed tasks for trend chart.")

    print("Charts saved successfully in charts folder.")       

def main():
    tasks = load_tasks()

    while True:
        print("\n" + "=" * 45)
        print("          TASKINTEL")
        print("     Productivity Management System")
        print("=" * 45)

        print("1. Add Task")
        print("2. Update Task")
        print("3. Delete Task")
        print("4. Search Task")
        print("5. Display All Tasks")
        print("6. Productivity Analysis")
        print("7. Generate Charts")
        print("8. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            update_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            search_task(tasks)
        elif choice == "5":
            display_tasks(tasks)
        elif choice == "6":
            analyze_productivity(tasks)
        elif choice == "7":
            generate_charts(tasks)
        elif choice == "8":
            print("Thank you for using TaskIntel!")
            break
        else:
            print("Error: Invalid menu choice.")


if __name__ == "__main__":
    try:
        main()
    except OSError as error:
        print("File handling error:", error)
    except (ValueError, csv.Error) as error:
        print("Invalid data:", error)
    except (KeyboardInterrupt, EOFError):
        print("\nApplication closed safely.")

