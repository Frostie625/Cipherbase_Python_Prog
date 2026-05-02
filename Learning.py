code = ""
while code != "OFFICE2026":
     print("Code Denied")
     code = input("What is the code:\n")
     trial = int(input("Kindly input the number of trials\n"))
     if trial == 3:
         print("YOU ARE A THIEF!!!!")
else:
      print("Code Accepted")