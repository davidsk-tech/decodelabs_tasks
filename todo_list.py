my_tasks = []

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Quit")
    
    choice = input("Choose (1-3): ").strip()
    
    if choice == "1":
        task = input("Enter task: ").strip()
        if task:
            my_tasks.append(task)
            print(f"✅ Added: '{task}'")
        else:
            print("⚠️ Task cannot be empty.")
    
    elif choice == "2":
        if not my_tasks:
            print("📋 No tasks yet!")
        else:
            print("\n--- Your To-Do List ---")
            for i, task in enumerate(my_tasks, 1):
                print(f"{i}. {task}")
            print("-----------------------")
    
    elif choice == "3":
        print("👋 Goodbye!")
        break
    
    else:
        print("⚠️ Enter 1, 2, or 3 only.")