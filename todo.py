# To-Do App by S Mubasheera Anjum

tasks = []

def view_tasks():
    if not tasks:
       print("No tasks yet!")
       return
    for i, t in enumerate(tasks, 1):
        print(f"{i}. {t}")

while True:
    print("n\--- TO-DO APP ---")
    print("1. Add 2. View 3. Exit")
    choice = input("Choose:")
    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task Added!")
    elif choice == "2":
        view_tasks()
    elif choice =="3":
        print("Bye!")
        break
    else:
        print("Invalid choice")
            
