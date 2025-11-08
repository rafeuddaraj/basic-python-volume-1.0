import random

tasks = []

def addTask (task):
    id = random.randrange(1,1000)
    data = {
        "id":id,
        "task":task
    }
    tasks.append(data)

addTask("Hello")

def deleteTask (id):
    for task in tasks:
        if task["id"] == id:
            task["task"] = ""
            return
        
    return "Id is missing"
        

# print(deleteTask(101))

def showTask (id):
    for task in tasks :
        if task['id'] == id:
            return task
    return "Task not found!"


while True:
    print("1. Add Task")
    print("2. Delete Task")
    print("3. Show Task")
    print("4. Show All Task")
    print("q. exit")
    inp = input("Enter option : ")
    if inp == "1":
        task = input("Enter your task : ")
        addTask(task)
        print("Add task success")
    elif inp == "2":
        taskId = int(input("Enter your task id : "))
        res = deleteTask(taskId)
        print("Delete task success", res)
    elif inp == "3":
        taskId = int(input("Enter your task id : "))
        res = showTask(taskId)
        print(res)
    elif inp == "4":
        print(tasks)
    else:
        break
    

    