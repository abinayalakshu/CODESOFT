tasks = []

while True:
    print("\n1.Add  2.View  3.Update  4.Delete  5.Exit")
    ch = input("Enter choice: ")

    if ch == "1":
        t = input("Enter task: ")
        tasks.append(t)
        print("Added")

    elif ch == "2":
        if tasks == []:
            print("No tasks")
        else:
            for i in range(len(tasks)):
                print(i+1, tasks[i])

    elif ch == "3":
        for i in range(len(tasks)):
            print(i+1, tasks[i])
        n = int(input("Enter number: "))
        if n <= len(tasks):
            tasks[n-1] = input("Enter new task: ")
            print("Updated")

    elif ch == "4":
        for i in range(len(tasks)):
            print(i+1, tasks[i])
        n = int(input("Enter number: "))
        if n <= len(tasks):
            tasks.pop(n-1)
            print("Deleted")

    elif ch == "5":
        break

    else:
        print("Wrong choice")
