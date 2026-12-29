todos = []


print("### Enter quit to stop adding your task ###")



while True:
      command = input("Enter what you want to do add / list / mark / quit:")

      if command == "add" : 
        todo = input("Enter a  task: ")
        todos.append({
           "todo" :todo, 
            "done" : False
        })
      elif command == "list" :
        print("your tasks are")
        for number, todo in enumerate(todos, start=1):
         print(f"{number}. {todo}")
      elif command == "mark":
         
         todoNum =int( input ("Enter the todo number to set it completed")) - 1
            
         sObj = todos[todoNum]
         sObj["done"] = True

      elif command == "quit":
         break
      else : 
        print("Invalid command")

  

      



