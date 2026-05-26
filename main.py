#Starting print
print("In this program I have reversed the order of numbers.")

#Taking input
n = int(input("Enter the number: "))
print("Numbers from {0} to {1} are:".format(n,1))

for i in range(n,0,-1):
    print("The numbers are:", i)