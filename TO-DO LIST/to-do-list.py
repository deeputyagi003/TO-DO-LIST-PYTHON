import json
def load_tasks():
    try:
        with open("tasks.json","r")as file:
            return json.load(file)
    except(FileNotFoundError,json.JSONDecodeError):
        return[]
    
tasks=load_tasks()

def save_tasks():
    with open("tasks.json","w") as file:
        json.dump(tasks,file,indent=4)
        
def add_tasks():
    task=input("Enter your task:").strip()
    if task=="":
        print("Task cannot be empty")
    else:
        tasks.append({
            "task":task,
            "completed":False
        })
        save_tasks()
        print("Task Added Successfully")


def view_tasks():
    if not tasks:
        print("No tasks Available")
    else:
        print("/n-----YOUR TASKS-------")
        for i,task in enumerate (tasks,start=1):
            if task["completed"]==True:
                status="Completed"
            else:
                status="Pending"
            print(f"{i}.{task['task']}-{status}")
        
def complete_tasks():
    view_tasks()
    if not tasks:
        return
    try:
        number=int(input("Enter task number to complete:"))
        if 1<=number<=len(tasks):
            tasks[number-1]["completed"]=True
            save_tasks()
            print("Task Completed Successfully")
        else:
            print("Invalid Task Number")
            
    except ValueError:
        print("Please enter a valid Number")



def delete_tasks():
    view_tasks()
    if not tasks:
        return
    try:
        number=int(input("Enter task number to delete:"))
        if 1<=number<=len(tasks):
            removed=tasks.pop(number-1)
            save_tasks()
            print("Deleted Task Successfully")
        else:
            print("Invalid Task Number")
            
    except ValueError:
        print("Please enter a valid number")        
            
while True:
    print("/n----TO-DO LIST-----")
    print("1.ADD TASK:")
    print("2.VIEW TASK:")
    print("3.COMPLETE TASK:")
    print("4.DELETE TASK:")
    print("5.EXIT:")
    
    choice=input("Enter your choice:").strip()
    if choice=="1":
        add_tasks()
    elif choice=="2":
        view_tasks()
    elif choice=="3":
        complete_tasks()
    elif choice=="4":
        delete_tasks()
    elif choice=="5":
        print("Good Bye")
        break
    else:
        print("Invalid Choice")