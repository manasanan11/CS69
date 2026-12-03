
print("Welcome to Fruit smoothie shop")

Menu = ["Orange Smoothie", "Banana Smoothie", "Mango Smoothie", "Pineapple Smoothie"]

while True:
    print("\n----------------")
    print("Q = Exit")
    print("C = Add Menu")
    print("R = Total Menu")
    print("U = Update Menu")
    print("D = Delete Menu")
    print("----------------")

    choice = input("Select Command : ")

    if choice == "C":
        #Add
        print("เมนูทั้งหมด : ",Menu)
        name = input("New Menu :")
        Menu.append(name)
        print("เมนูที่เพิ่มแล้ว : ",Menu)

    elif choice == "U":
        #Update
        length = len(Menu)
        pos = input(f"ตำแหน่งของข้อมูล : เช่น 1,2 หรือ 3 โดยมีเมนูทั้งหมด {length} รายการ ระบุตำแหน่ง : ")
        new_data = input("อัพเดทเมนูใหม่: ")
        pos = int(pos)
        Menu[pos-1] = new_data
        print("Menu : ",Menu)

    elif choice == "D":
        #Delete
        length = len(Menu)
        pos = input(f"ตำแหน่งของข้อมูล : เช่น 1,2 หรือ 3 โดยมีเมนูทั้งหมด {length} รายการ ระบุตำแหน่ง : ")
        pos = int(pos)
        Menu.pop(pos-1)
        print(Menu)

    elif choice == "R":
        #Total Menu
        print("เมนูทั้งหมด : ",Menu)
        print("Total Menu : ",len(Menu))

    elif choice == "Q":
        print("Exit Program")
        break

    else:
        print("Invalid Shortcut! Please try again.")
print("----------------")
print("Powered By : มนัศนันท์ ชินอักษร 694245017")