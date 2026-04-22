tasks=[]

try:
    with open("task_manager.txt", "r") as file:
        for line in file:
            name, status = line.strip().split(" - ")
            tasks.append({"name": name, "status": status})
except:
    pass

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Mark Task Done")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter task name: ")
        task = {"name": name, "status": "pending"}
        tasks.append(task)
        print("Task added")
    
    elif choice == "2":
        if not tasks:
            print("No tasks to show")
        else:
            for i, task in enumerate(tasks):
                print(f"{i}. {task['name']} - {task['status']}")
                #alternate:
                #print(i, task["name"], "-", task["status"])
        
    elif choice == "3":
        index = int(input("Enter task index to delete: "))
        if 0 <= index < len(tasks):
            del tasks[index]
            print("Task deleted")
        else:
            print("Invalid index")

    elif choice =="4":
        index= int(input("enter index of task you completed: "))
        if 0 <= index < len(tasks):
            tasks[index]["status"] = "completed"
            print("Task marked as done")
        else:
            print("Invalid index")


    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice")

with open("task_manager.txt", "w") as file:
    for task in tasks:
        file.write(f" {task['name']} - {task['status']}\n")