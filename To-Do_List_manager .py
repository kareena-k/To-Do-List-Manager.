#    To-Do List Manager
# A simple python CLI app to manage tasks.

# ----lists for tasks-----
tasks=["a","b","c","d","e","f","g","h","i","j"]
completedtasks=["c","d","e"]

# ----Function: Add a task----
def add(task_name):
    tasks.append(str(task_name))
    print("Done!")

# ----Function: remove a task----
def remove(task_name):
    tasks.remove(task_name)
    print("Done!")

    # ----Function: Mark Task as Done----
def mark_as_done(task_name):
    tasks.remove(task_name)
    completedtasks.append(task_name)
    print("Done!")

# ----Function:Mark Task as Undone----
def mark_as_undone(task_name):
    completedtasks.remove(task_name)
    tasks.append(task_name)

# ----Main Program Loop----

while True:
    print(" \n To-Do List manager")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove a Task")
    print("4. Mark Task as Done")
    print("5. View Completed Tasks")
    print("6. Mark Task as Undone")
    print("7. Exit \n ")
    task=int(input("Enter your choice: "))
    if task==1:
        task_name=str(input("Enter the task: "))
        add(task_name)
        print("\n")

    elif task==2:
        print(tasks)
        print("\n")

    elif task==3:
        task_name=str(input("Enter the task you want to remove: "))
        remove(task_name)
        print("\n")

    elif task==4:
        task_name=str(input(" Enter the you have completed: "))
        mark_as_done(task_name)
        print("\n")


    elif task==5:
        print(completedtasks)
        print("\n")

    elif task==6:
        task_name=str(input("Enter task you want to mark as undone: "))
        mark_as_undone(task_name)
        print("Done!")

    elif task==7:
        print("Program exited. Good bye.")
        break

    else:
        print("Something is wrong! press from 1 to 7.")
        print("\n")