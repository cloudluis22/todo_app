from functions import get_todos, write_todos
import time

while True:
    user_action = input("Type add, show, edit, complete or exit: ")
    user_action = user_action.strip()
   
    if user_action.startswith("add") or user_action.startswith("new"):

        todo = user_action[4:]

        todos = get_todos()
                    
        todos.append(todo + "\n")

        write_todos(todos)

    elif user_action.startswith("show"):

        todos = get_todos()

        for index, todo in enumerate(todos):
            todo = todo.strip("\n")
            print(f"{index + 1}.- {todo}")

    elif user_action.startswith("edit"):
        try:            
        
            number = int(user_action[5:])
            number = number - 1

            todos = get_todos()

            new_todo = input("Enter the new todo: ")
            todos[number] = new_todo + "\n"

            write_todos(todos)
            print("Todo modified successfully!")    
             
        except ValueError:
            print("Your command is not valid, please try again.")
            continue
        except IndexError:
            print("There is no item with that number.")
            continue

    elif user_action.startswith("complete"):
        try:
            number = int(user_action[9:])
            todos = get_todos()

            index = number - 1
            todo_to_remove = todos[index].strip('\n')
            todos.pop(index)

            write_todos(todos)

            message = f"Todo  {todo_to_remove} was removed from the list."
            print(message)
        except IndexError:
            print("There is no item with that number.")
            continue
            
    elif user_action.startswith("exit"):
        break
    else:
        print("Command is not valid.")
            
print("Bye!")