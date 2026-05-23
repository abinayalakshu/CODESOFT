contacts = []
while True:
    print("\n1.Add 2.View 3.Search 4.Delete 5.Exit")
    ch = input("Choice: ")
    if ch == "1":
        n = input("Name: ")
        p = input("Phone: ")
        e = input("Email: ")
        a = input("Address: ")
        contacts.append([n, p, e, a])
        print("Added")
    elif ch == "2":
        if contacts == []:
            print("No contacts")
        else:
            for i in range(len(contacts)):
                print(i+1, contacts[i][0], "-", contacts[i][1])
    elif ch == "3":
        s = input("Search: ")
        found = False
        for c in contacts:
            if s.lower() in c[0].lower() or s in c[1]:
                print("Name:", c[0])
                print("Phone:", c[1])
                print("Email:", c[2])
                print("Address:", c[3])
                found = True
        if not found:
            print("Not found")
    elif ch == "4":
        if contacts == []:
            print("No contacts to delete")
        else:
            for i in range(len(contacts)):
                print(i+1, contacts[i][0])
            try:
                num = int(input("Enter number: "))
                if 1 <= num <= len(contacts):
                    contacts.pop(num-1)
                    print("Deleted")
                else:
                    print("Invalid number")
            except:
                print("Enter only number")
    elif ch == "5":
        print("Exit")
        break
    else:
        print("Wrong choice")
