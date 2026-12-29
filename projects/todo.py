import json


try : 
 with open("todos.json", "r") as file:
    todos = json.load(file)
except FileNotFoundError:
   todos = []
def save_todos():
   with open("todos.json" , "w") as file:
      json.dump(todos, file)


print("### Enter quit to stop adding your task ###")


def ask_task_index(message):
    try:
        index = int(input(message)) - 1
    except ValueError:
        print("It's not a number")
        return None

    if index < 0 or index >= len(todos):
        print("Invalid number")
        return None

    return index
   



while True:
      command = input("Enter what you want to do add / list / mark / delete / quit:")

      if command == "add" : 
        todo = input("Enter a  task: ")
        todos.append({
           "todo" :todo, 
            "done" : False
        })
        save_todos()

      elif command == "list" :
        print("your tasks are")
        for number, todo in enumerate(todos, start=1):
         if(todo["done"]):
          print(f"{number}. [x] {todo['todo']}")
         else : 
            print(f"{number}. [] {todo['todo']}")
         
        

      elif command == "mark":
        
         todoNum = ask_task_index("Enter the todo number you want to mark true")
         if todoNum is None:
            continue
            
         sObj = todos[todoNum]
         sObj["done"] = True
         save_todos()

      elif command == "delete":
         
         index = ask_task_index("Enter the todo number you want to delete ")
           
         if index is None:
            continue

         todos.pop(index)
         save_todos()

      elif command == "quit":
         break
      else : 
        print("Invalid command")

  

      



