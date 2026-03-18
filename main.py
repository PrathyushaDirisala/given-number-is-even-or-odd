num = int(input("Enter a number"))
for i in range(1, num):
  if num % 2 == 0:
    print("Given number is even")
    break
else:
  print("Given number is odd")
