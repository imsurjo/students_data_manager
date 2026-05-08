DATA_FILE = "students_data.txt"
try:
  with open (DATA_FILE, "r") as f:
    data = f.read()
except FileNotFoundError:
  with open (DATA_FILE, "a") as f:
    f.write("")
while True:
    print("---------- Welcome to students result manager ----------")
    print("1. Add Students")
    print("2. View Students")
    print("3. Check Students")
    print("4. Edit student credentials")
    print("5. Delete student")
    print("6. Exit")
    
    user_input = input("Enter your choice: ")

# add student logic 

    if user_input == "1":
        name = input("Enter student name: ")
        marks = int(input("Enter student marks: "))
        with open (DATA_FILE, "a") as f:
          f.write(f"{name}:{marks}\n")
        print(f"{name} --- Student data added successfully\n")

# view student logic 

    elif user_input == "2":
      try:
        with open (DATA_FILE, "r") as f:
          data = f.read()
      except FileNotFoundError:
        print("Something went wrong !")
      if not data:
        print("Student data not found !\n")
      else:
        print(data)

# check result logic 

    elif user_input == "3":
      try:
        with open (DATA_FILE, "r") as f:
          data = f.read()
      except FileNotFoundError:
        print("Something went wrong !")
      search_name = input("Enter student name to check result: ")
      student = data.splitlines()
      for line in student:
        name, marks = line.strip().split(":")
        if search_name.lower() == name.lower():
          marks = int(marks)
          if marks > 25:
            print("PASS\n")
          else:
            print("FAIL\n")
          break
      else:
        print("Student not found !\n")

# edit student logic

    elif user_input == "4":
      try:
        with open (DATA_FILE, "r") as f:
          data = f.read()
      except FileNotFoundError:
        print("Something went wrong !\n")
      search_name = input("Enter student name to edit credentials: ")
      new_marks = input("Enter new marks: ")
      student = data.splitlines()
      updated_data = ""
      for line in student:
        name, marks = line.strip().split(":")
        if search_name.lower() == name.lower():
          updated_data += f"{name}:{new_marks}\n"
          print(f"Data successfully updated - {name} : {new_marks}\n")
        else:
          updated_data += line + "\n"
      try:
        with open (DATA_FILE, "w") as f:
          f.write(updated_data)
      except FileNotFoundError:
        print("Something went wrong !\n")

# delete student logic 

    elif user_input == "5":
      try:
        with open (DATA_FILE, "r") as f:
          data = f.read()
      except FileNotFoundError:
        print("Something went wrong !\n")
      search_name = input("Enter student name to delete: ")
      students = data.splitlines()
      updated_data = ""
      for line in students:
        name, marks = line.strip().split(":")
        if name.lower() != search_name.lower():
          updated_data += line + "\n"
        else:
          print(f"Student deleted successfully\n")
      try:
        with open(DATA_FILE, "w") as f:
          f.write(updated_data)
      except FileNotFoundError:
        print("Something went wrong !\n")

# exit logic
 
    elif user_input == "6":
        print("Exiting.....\n")
        break

# invalid choice logic 
        
    else:
            print("Invalid input, please choose a valid option from the list.\n")    
            
            
