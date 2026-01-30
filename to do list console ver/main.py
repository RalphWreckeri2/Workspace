import db_manager as db


def show_menu():
    print("\n--- ✅ MY TO-DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Mark Task as Ongoing")
    print("5. Delete Task")
    print("6. Quit")
    return input("👉 Choose an option: ")


def main():
    # 1. First run: Ensure database exists
    # print("⚙️  Loading...")
    # db.get_connection()
    # print("👍 Ready!")

    # 2. Start the Loop
    while True:
        choice = show_menu()

        if choice == "1":
            task = input("   What do you need to do? ")
            if db.add_task(task):
                print(f"   ✨ Added: '{task}'")

        elif choice == "2":
            tasks = db.list_tasks()
            print("\n   YOUR TASKS:")
            if not tasks:
                print("   (No tasks yet! Time to relax?)")
            for t in tasks:
                # t[0] is ID, t[1] is Name, t[2] is Status
                print(f"   [{t[0]}] {t[1]}  -- {t[2]}")

        elif choice == "3":
            # 1. Show tasks first
            tasks = db.list_tasks()
            for t in tasks:
                # Format: [ID] Name -- Status
                print(f"   [{t[0]}] {t[1]} -- {t[2]}")

            try:
                task_id = int(input("   Enter ID to mark as completed: "))

                # 2. Find the task NAME before we update it
                task_name = None
                for t in tasks:
                    if t[0] == task_id:
                        task_name = t[1]
                        break

                if task_name:
                    # 3. Update the database
                    if db.mark_task_completed(task_id):
                        # 4. Print the exact format you wanted: [ID] Name -- Completed
                        print(f"   [{task_id}] {task_name} -- Completed")
                    else:
                        print("   ❌ Database error.")
                else:
                    print("   ❌ Task not found.")

            except ValueError:
                print("   ❌ Please enter a number.")

        elif choice == "4":
            tasks = db.list_tasks()
            for t in tasks:
                print(f"   [{t[0]}] {t[1]} -- {t[2]}")

            try:
                task_id = int(input("   Enter ID to mark as ongoing: "))

                task_name = None
                for t in tasks:
                    if t[0] == task_id:
                        task_name = t[1]
                        break

                if task_name:
                    if db.mark_task_ongoing(task_id):
                        print(f"   [{task_id}] {task_name} -- Ongoing")
                    else:
                        print("   ❌ Database error.")
                else:
                    print("   ❌ Task not found.")

            except ValueError:
                print("   ❌ Please enter a number.")

        elif choice == "5":
            # Show tasks first so they know the ID
            tasks = db.list_tasks()
            for t in tasks:
                print(f"   [{t[0]}] {t[1]}")

            try:
                task_id = int(input("   Enter ID to delete: "))
                if db.remove_task(task_id):
                    print(f"   🗑️  Task {task_id} deleted.")
                else:
                    print("   ❌ Task not found.")
            except ValueError:
                print("   ❌ Please enter a number.")

        elif choice == "6":
            print("Bye! 👋")
            break


if __name__ == "__main__":
    main()
