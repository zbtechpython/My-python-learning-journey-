t = []
while True:
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")
    print("4.Delete task")
    c = input("Enter your choice: ")
    if c == "1":
        tt = input("Enter Task: ")
        t.append(tt)
        print("Task Added!")
    elif c == "2":
           if t ==[]:
           	print(" No task yet")
           else:
                for tt in t:
                	print(tt)
        
    elif c == "3":
        print("We are out of task list")
        break
    elif c=="4" :
         o=int(input("Enter your roemoveing task number:"))
         if o >=len(t):
         	 print(" no task of this number")
         else:
           t.pop(o)
           print("task removed")
    else:
          print("Invalid Choice!")
 		
 
 