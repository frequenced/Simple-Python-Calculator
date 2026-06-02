# calculator made by frequenced

while True:
	first_num = input("Enter the first number: ")
	second_num = input("Enter the second number: ") 

	print (first_num)
	print (second_num)

	confirmation = input("Is this information correct?(Y/N): ")	
	
	if confirmation == "y":
		num1 = int(first_num)
		num2 = int(second_num)
		operation = input("What will be your operation? (+,-,*,/) : ")
		if operation == "+":
			num3 = num1+num2
			print (num3)
			input()
			quit()
		elif operation == "-":
			num3 = num1-num2
			print (num3)
			input()
			quit()
		elif operation == "*":
			num3 = num1*num2
			print (num3)
			input()
			quit()
		elif operation == "/":
			num3 = num1/num2
			print (num3)
			input()
			quit()
		else:
			quit()
	else:
		quit()
