print("Please enter your marks obtained in 5 Subjects: ")

markOne = int(input())

markTwo = int(input())

markThree = int(input())

markFour = int(input())

markFive = int(input())

tot = markOne+markTwo+markThree+markFour+markFive 

avg = tot/5

if avg>91 and avg<100:
    print("congtatuations, your grade is A1")

elif avg>=81 and avg<92:
    print("YOUR GRADE IS A2 ")

elif avg>=71 and avg<81:
    print("YOUR GRADE IS B1 ")

elif avg>=61 and avg<71:
    print("YOUR GRADE IS B2 ")

elif avg>51 and avg<61:
    print("YOUR GRADE IS C1 : O ")

elif avg>41 and avg<51:
    print("YOUR GRADE IS C2 : O ")

else:
    print("oh no you FAIL :(")