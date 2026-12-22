contact = {
    "Ravi" : "9992222330",
    "Priya" : "8989898989",
    "Kabir" : "9087654322"
}
while True:
    print("\n1. Search  \n2. Names  \n3. All Contacts  \n4. Clear  \n5. Exit\n")
    choice = int(input("Choose from 1-5 : "))

    if choice == 1:
        name = input("Enter Name :")
        print(contact.get(name, "Not Found"))
    elif choice == 2:
        for name in contact.keys():
            print(name)
    elif choice == 3:
        for name,number in contact.items():
            print(name, ":", number)
    elif choice == 4:
        contact.clear()
        print("All contacts deleted")
    elif choice == 5:
        break
    else:
        print("Inavlid choice")