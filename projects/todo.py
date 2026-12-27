todos = []

print("### Enter quit to stop adding your task ###")



while True:
      todo = input("Enter a task: ")
      if todo == "quit" : 
       break
      
      todos.append(todo)


print("your tasks are")
for number, todo in enumerate(todos, start=1):
  print(f"{number}. {todo}")
  

      



