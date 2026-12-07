import storage
import task_manager as tm


def get_int(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        raise ValueError("Please enter a valid number.")


def main():
    tasks = storage.load_tasks()
    while True:
        print("\n=== Productivity Tracker ===")
        print("1. Add task\n2. View tasks\n3. Update task\n4. Delete task")
        print("5. Search\n6. Mark completed\n7. Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                title = input("Title: ")
                cat = input(f"Category {tm.CATEGORIES}: ").title()
                pri = input(f"Priority {tm.PRIORITIES}: ").title()
                due = input("Due date (YYYY-MM-DD): ")
                tm.add_task(tasks, title, cat, pri, due)
                storage.save_tasks(tasks)
                print("Task added.")
            elif choice == "2":
                tm.display_tasks(tasks)
            elif choice == "3":
                tid = get_int("Task ID: ")
                print("Leave blank to keep current value.")
                tm.update_task(
                    tasks, tid,
                    title=input("New title: ").strip(),
                    category=input("New category: ").title(),
                    priority=input("New priority: ").title(),
                    due_date=input("New due date: "),
                )
                storage.save_tasks(tasks)
                print("Task updated.")
            elif choice == "4":
                tm.delete_task(tasks, get_int("Task ID: "))
                storage.save_tasks(tasks)
                print("Task deleted.")
            elif choice == "5":
                tm.display_tasks(tm.search_tasks(tasks, input("Keyword: ")))
            elif choice == "6":
                tm.update_task(tasks, get_int("Task ID: "), status="Completed")
                storage.save_tasks(tasks)
                print("Marked completed.")
            elif choice == "7":
                print("Bye!")
                break
            else:
                print("Invalid choice, enter 1-7.")
        except (ValueError, KeyError) as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()