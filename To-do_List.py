todo_list = []

def show_list():
    if not todo_list:
        print("Your to-do list is empty.")
    else:
        print("Your To-Do List:")
        for idx, task in enumerate(todo_list):
            print(f"{idx + 1}. {task}")

while True:
    print("\nChoose an option: add, remove, view, quit")
    action = input("> ").lower()
    
    if action == "add":
        task = input("Enter a task: ")
        todo_list.append(task)
        print("Task added.")
    elif action == "remove":
        show_list()
        task_num = int(input("Enter the task number to remove: "))
        if 1 <= task_num <= len(todo_list):
            removed = todo_list.pop(task_num - 1)
            print(f"Removed: {removed}")
        else:
            print("Invalid task number.")
    elif action == "view":
        show_list()
    elif action == "quit":
        print("Goodbye!")
        break
    else:
        print("Unknown command.")
