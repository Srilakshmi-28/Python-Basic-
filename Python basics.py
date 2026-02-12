a,b = map(int,input("Enter two numbers:").split())
print(a+b)

#taking list input
#nums = list(map(int,input("Enter numbers:").split()))
#print(nums)

#words = input("Enter words:").split()
#print(words)

#taking comma
#data = input("Enter values:").split(",")
#print(data)

#x=eval("10 + 20")
#print(x)

#expr = input("Enter expression:")
#result = eval(expr)
#print("result =",result)

#lst = eval(input("Enter a list:"))

#name = input("Enter name:")
#if name=="admin":
    #print("welcome admin!")
#else:
    #print("Hello user")

#text = "Hello world"
#print(text.split())
#print(text.lstrip())
#print(text.rstrip())

#s = input("Enter text:").lower()
#print("Cleaned text =",s)

#words = ["Python","is","awesome"]
#sentence = " ".join(words)
#print(sentence)

#text = "i like java"
#text = text.replace("java","python")
#print(text)

#s = input("enter a string:")
#print(s.isalpha())
#print(s.isnumeric())
#print(s.isalnum())

name = input("Enter your name:").title()
marks = list(map(int,input("enter marks:").split()))
average = sum(marks)/len(marks)
print("student:",name)
print("marks:",marks)
print("average:",average)