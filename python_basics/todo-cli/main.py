from storage import load_tasks, save_tasks


def main():
    tasks = load_tasks()

    while True:
        print("\n1) Add  2) List  3) Done  4) Delete  5) Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            title = input("Task title: ").strip()
            if not title:
                print("Title cannot be empty")
                continue
            new_id = max((t["id"] for t in tasks), default=0) + 1
            tasks.append({"id": new_id, "title": title, "done": False})
            save_tasks(tasks)
            print("Task added")

        elif choice == "2":
            if not tasks:
                print("Your task list is empty")
            else:
                for t in tasks:
                    mark = "x" if t["done"] else " "
                    print(f"[{mark}] {t['id']}. {t['title']}")
                remaining = sum(1 for t in tasks if not t["done"])
                print(f"{remaining} tasks remaining")

        elif choice == "3":
            raw = input("Task id: ").strip()
            if not raw.isdigit():
                print("Please enter a number")
                continue
            tid = int(raw)
            for t in tasks:
                if t["id"] == tid:
                    t["done"] = True
                    save_tasks(tasks)
                    print("Task marked as done")
                    break
            else:
                print("Task id not found")

        elif choice == "4":
            raw = input("Task id: ").strip()
            if not raw.isdigit():
                print("Please enter a number")
                continue
            tid = int(raw)
            for i, t in enumerate(tasks):
                if t["id"] == tid:
                    del tasks[i]
                    save_tasks(tasks)
                    print("Task deleted")
                    break
            else:
                print("Task id not found")

        elif choice == "5":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()