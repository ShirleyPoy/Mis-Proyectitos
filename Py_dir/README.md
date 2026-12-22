# Python Programs

- Hello_World.py
- todo_list.py

## Hello_World.py

Prints a **"Hello World"** text.

### Structure

Just a simple: `print("Hello World")`

## todo_list.py

It is a program for creating a list of goals or notes.

### Libraries
- `os`

### Functions
- `clear_screen()`
- `list_of_item(item_list)`
- `add_item(item_list)`
- `del_item(item_list)`
- `view_list(item_list)`
- `menu()`

### Variables

#### list_of_item(item_list):

- In a `for` loop:
    
    - `idx`
    - `item`

#### add_item(item_list):

- `amount`
- `item`

- In a `for` loop:
    - `i`

#### del_item(data_item):

- `item_list_index`

#### menu():

- `option`
- `item_list`

### Structure

First clear the entire terminal. Then call the `menu()` function. Where the user must choose from several options (`1, 2, 3, . . .`) and exit

(`0`). The option  `1` calls the function `add_item(item_list)`, that prompts the user to enter the number of items to include on a list. Option

`2` calls `del_item(item_list)`, which asks the user which item number to delete. If it exists, it removes that item from the list; entering `0`

returns to the menu. Option `3` calls `view_list(item_list)`, which show the entire list. If the list is empty, it displays a message: "*Nothing

yet.*" in the terminal. Option `0` stops the program and clears the screen again.
