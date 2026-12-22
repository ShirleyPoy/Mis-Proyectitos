# Todo list program.

import os

def clear_screen(): # Clear the Screen

    if os.name == "nt": # If the OS is Windows (NT)
        os.system("cls")
    else:
        os.system("clear")

def list_of_item(item_list):
    
    print("")

    for idx, item in enumerate(item_list):
        print(f"{idx + 1}. {item}")

def add_item(item_list):

    clear_screen()
    
    while True:
        try:
            clear_screen()
            amount = int(input("\nEnter the number of items.\nEnter \"0\" to exit.\n> "))
            if amount > 0:
                for i in range(amount):
                    clear_screen()
                    item = input(f"\nItem {i + 1}:\n> ")
                    item_list.append(item)
                break
            
            elif amount == 0:
                break

            else:
                clear_screen()
                print("\nInvalid Amount.\n")
                input("Press Enter.")

        except ValueError:
            clear_screen()
            print("\nInvalid Value\n")
            input("Press Enter.")

    return item_list

def del_item(item_list): 
    
    clear_screen()
    item_list_index = None

    if item_list != []:
        while True:
            try:
                while item_list_index != 0 and item_list != []:

                    list_of_item(item_list)
                    print("0. Exit")

                    item_list_index = int(input("Which item do you want delete?: "))

                    if 1 <= item_list_index <= len(item_list):
                        del item_list[(item_list_index - 1)]
                        clear_screen()
                    elif item_list_index == 0:
                        break
                    else:
                        clear_screen()
                        print("Wrong Value")
                break

            except ValueError:
                clear_screen()
                print("Wrong Value")
    
    else:
        print("\nNothing yet.\n")
        input("Press Enter.")

def view_list(item_list):
    
    clear_screen()

    if item_list != []:

        list_of_item(item_list)
    
    else:

        print("\nNothing yet.")

    input("\nPress Enter.")

def menu(): # Program Menu
    
    option = None
    item_list = []

    print("\nWelcome to the Program!")
    
    while option != "0": # The program don't finish until
                         # otherwise indicated.
        print("\n1. Add Items.\n"
              "2. Delete Items.\n"
              "3. View List.\n"
              "0. Exit.\n")

        option = input("Enter a Number: ")

        if option == "1":
            add_item(item_list)
        elif option == "2":
            del_item(item_list)
        elif option == "3":
            view_list(item_list)
        elif option == "0":
            break
        else:
            clear_screen()
            print("\nWrong Value.\n")
            input("Press Enter.")
        
        print("\n")

        clear_screen()

# The screen clears in the begin and the finish of the program.
if __name__ == "__main__":

    clear_screen()
    menu()
    clear_screen()
