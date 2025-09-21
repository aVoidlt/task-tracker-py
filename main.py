class TaskManager:
    def __init__(self):
        self.tasks = {
            "todo": [],
            "progressing": [],
            "done": []
        }

    def add_task(self, task_name):
        self.tasks["todo"].append(task_name)
        print(f"Task '{task_name}' added to TODO.")

    def delete_task(self, task_name, from_status):
        if task_name in self.tasks[from_status]:
            self.tasks[from_status].remove(task_name)
            print(f"Task '{task_name}' deleted from {from_status}.")
        else:
            print(f"Task '{task_name}' not found in {from_status}.")

    def move_task(self, task_name, from_status, to_status):
        if task_name in self.tasks[from_status]:
            self.tasks[from_status].remove(task_name)
            self.tasks[to_status].append(task_name)
            print(f"Task '{task_name}' moved from {from_status} to {to_status}.")
        else:
            print(f"Task '{task_name}' not found in {from_status}.")
        
    def list_tasks(self):
        for status, tasks in self.tasks.items():
            print(f"\n{status.upper()}:")
            for task in tasks:
                print(f" - {task}")
        print()

def main():
    print("Task Tracker Application")
    
    manager = TaskManager()

    while True:
        print("\n--- Options: add, move, list, exit ---")
        choice = input("Choose an option: ").strip().lower()
        
        if choice == "add":
            task_name = input("Enter task name: ").strip()
            manager.add_task(task_name)
        elif choice == "move":
            task_name = input("Enter task name to move: ").strip()
            from_status = input("Move from (todo/progressing/done): ").strip().lower()
            to_status = input("Move to (todo/progressing/done): ").strip().lower()
            manager.move_task(task_name, from_status, to_status)
        elif choice == "list":
            manager.list_tasks()
        elif choice == "exit":
            print("Exiting Task Tracker. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":  
    main()