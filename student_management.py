
import json

def add_student(name,age,marks):
  with open('student2.json',"r") as file:
    data = json.load(file)
  student1 = {
    "name":name,
    "age":age,
    "marks":marks
  }
  data["students"].append(student1)
   
  with open("student2.json","w") as file:
    json.dump(data,file,indent=4)
  print("student added successfully!!")

def view_student():
  with open("student2.json","r") as file:
    data = json.load(file)
  if not data["students"]:
    print("student not found!!")
    return
  for s in data["students"]:
    print(f"Name: {s['name']}")
    print(f"age: {s['age']}")
    print(f"marks: {s['marks']}")
    print("-------------")

def search_student(name):
  with open("student2.json","r") as file:
    data = json.load(file)
    for s in data["students"]:
      if name.lower() == s["name"].lower():
         print(f"Name: {s['name']}")
         print(f"age: {s['age']}")
         print(f"marks: {s['marks']}")
         print("-------------")
         break
    else:
      print("student not found!!")

def update_student(name,new_marks):
    with open("student2.json","r") as file:
      data = json.load(file)
    

    for s in data["students"]:
      if name.lower() == s["name"].lower():
        s["marks"] = new_marks
        with open("student2.json","w") as file:
            json.dump(data,file,indent=4)
        print("marks updated successfully")
        break
    else:
      print("student not found")
   
def delete_student(name):
  with open("student2.json","r") as file:
    data = json.load(file)
  for s in data["students"]:
    if s["name"].lower() == name.lower():
      data["students"].remove(s)
      with open("student2.json","w") as file:
        json.dump(data,file,indent=4)
      print("student deleted successfully!!")
      break
  else:
    print("student not found")

def main():
  while True:
    print('''
welcome to student management system

1.add student
2.view students
3.search student
4.update marks
5.delete student
6.exit

''')
    user_input = input("enter: ").lower().strip()
    if user_input in ['1',"add student"]:
      name = input("enter student name: ")
      while True:
       try:
        age = int(input("enter student age: "))
        break
       except ValueError:
          print("enter an integer")
      while True:
       try:
        marks = float(input("enter student marks: "))
        break
       except ValueError:
        print("enter an integer")
      add_student(name,age,marks)
     
    elif user_input in ['2',"view students"]:
      view_student()
    elif user_input in ['3',"search student"]:
      student = input("enter student name: ")
      search_student(student)
    elif user_input in ['4',"update marks"]:
      a = input("enter student name: ")
      b = float(input("enter student updated marks: "))
      update_student(a,b)
    elif user_input in ["5","delete student"]:
      student = input("enter student name: ")
      delete_student(student)
    elif user_input in ["6","exit"]:
      print("good bye")
      break
    else:
      print("invalid input")

 


main()

# learning git - session 2 