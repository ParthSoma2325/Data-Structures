student = []

def insert():
	rollno = int(input("Enter roll number : "))
	name = input("Enter name : ")
	marks = int(input("Enter marks : "))
	
	#s = [{"Roll-number": rollno,"Student-name": name,"Marks": marks}]
	# for 2d we are storing as list of list so for accessing we use index not keys
	# for 1d we use list of dictionaries

	student.append([rollno,name,marks])



def display():
	if(len(student)==0):
		print("No records")
	else:
		for s in student:
			print("---------Student Details----------")
			print("Roll number : ",s[0])
			print("Name : ",s[1])
			print("Marks : ",s[2])

def search():
	roll = int(input("Enter the roll no. to search : "))
	
	for s in student:
		
		if roll == s[0]:
		
			print("-------Record Found-------")
			print("Name : ",s[1])
			print("Roll number : ",s[0])
			print("Marks : ",s[2])
			break

	else:
		print("-------No record found--------")


def delete():
	r = int(input("Enter the roll no. to delete : "))
	
	for s in student:
		
		if r == s[0]:
		
			student.remove(s)
			print("-------record Deleted--------")
			break

	else:
			print("-------No record found--------")
		

while True:

	print("1. Insert Student Record")
	print("2. Display Student Record")
	print("3. Search Student Record")
	print("4. Delete Student Record")

	choice= int(input("Enter the operation to perform : "))

	if choice == 1:
		insert()
	elif choice == 2:
		display()
	elif choice == 3:
		search()
	elif choice == 4:
		delete()
	else:
		print("Invalid choice")
