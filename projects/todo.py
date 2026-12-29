todos = []


print("### Enter quit to stop adding your task ###")



while True:
      command = input("Enter what you want to do add / list / mark / delete / quit:")

      if command == "add" : 
        todo = input("Enter a  task: ")
        todos.append({
           "todo" :todo, 
            "done" : False
        })
      elif command == "list" :
        print("your tasks are")
        for number, todo in enumerate(todos, start=1):
         if(todo["done"]):
          print(f"{number}. [x] {todo['todo']}")
         else : 
            print(f"{number}. [] {todo['todo']}")
         

      elif command == "mark":
         
         
         todoNum =int( input ("Enter the todo number to set it completed")) - 1
         
         if todoNum < 0 or todoNum >= len(todos):
            print("invalid todo number")
            continue
            
         sObj = todos[todoNum]
         sObj["done"] = True

      elif command == "delete":
         index = int(input("Enter the todo number you want to delete"))-1

         if index<0 or index>=len(todos):
            print("invalid number ")
            continue

         todos.pop(index)

      elif command == "quit":
         break
      else : 
        print("Invalid command")

  

      



