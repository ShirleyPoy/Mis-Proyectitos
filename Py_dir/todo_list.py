# Programa para enlistar.
import os

def clear_screen(): # Limpia la Pantalla

    if os.name == "nt": # Si el Sistema es Windows (NT)
        os.system("cls")
    else:
        os.system("clear")

def list_of_data(data_list):
    
    print("")

    for i in range(len(data_list)):
        print(f"{i+1}. {data_list[i]}")

def add_data(data_list):

    clear_screen()
    
    while True:
        try:
            amount = int(input("\nIngresa la cantidad de cosas: "))
            if amount > 0:
                for i in range(amount):
                    clear_screen()
                    task = input(f"\nDato {i + 1}:\n> ")
                    data_list.append(task)
            break
        except ValueError:
            print("Cantidad invalida")

    return data_list

def del_data(data_list): 
    
    clear_screen()
    data_list_index = None

    if data_list != []:
        while True:
            try:
                while data_list_index != 0 and data_list != []:

                    list_of_data(data_list)
                    print("0. Salir")

                    data_list_index = int(input("Cual quieres eliminar?: "))

                    if 1 <= data_list_index <= len(data_list):
                        del data_list[int(data_list_index - 1)]
                        clear_screen()
                    else:
                        clear_screen()
                        print("Valor Erroneo")
                break

            except ValueError:
                clear_screen()
                print("Valor Equivocado")
    
    else:
        print("\nNo hay nada.\n")
        input("Presiona Enter.")

def view_list(data_list):
    
    clear_screen()

    if data_list != []:

        list_of_data(data_list)
    
    else:

        print("\nNo hay nada.")

    input("\nPresiona Enter.")

def menu(): # Menú del programa
    
    option = None

    print("\nBienvenido al programa!")
    
    while option != "0": # El programa no termina
                         # Hasta que se marque
        print("\n1. Almacenar Datos\n"
              "2. Eliminar Datos\n"
              "3. Ver Lista\n"
              "0. Salir\n")

        option = input("Ingresa un número: ")

        if option == "1":
            add_data(data_list)
        elif option == "2":
            del_data(data_list)
        elif option == "3":
            view_list(data_list)
        
        print("\n")

        clear_screen()


data_list = []

# La pantalla se limpia al comenzar y al terminar el programa
if __name__ == "__main__":

    clear_screen()
    menu()
    clear_screen()
