from array import *

val = array('i',[1,2,3,4,1,1,1,1,5,6,7,8,5,7,9,6,3,4,5,7,8,9,6,4,3,5,6,4,3,56,3,2,2,9,10])

def print_val():
    print("------------------------------------------------------------------------------------------\narray = ",end="")
    for i in val:
        print(i,end=" ")

val.append(int(input("Enter number to add in array: ")))
print_val()

print("count = ",val.count(int(input("\nEnter number to count occurance time: "))))
print_val()

print("index = ",val.index(int(input("\nEnter number to count index: "))))
print_val()

val.pop(int(input("\nEnter index to remove: ")))
print_val()


val.remove(int(input("\nEnter number to remove: ")))
print_val()


val.insert(int(input("\nEnter index: ")),int(input("\nEnter number: ")))
print_val()
print("\n")

count = int(input("Enter how many number u wanna insert: "))
numbers = []
print("\n")
for i in range(count):
    numbers.append(int(input(f"Enter {i+1} number:")))
    
val.extend(numbers)   
print("\n")
print_val()

val.reverse()
print("\n")
print("reversed = ")
for i in val:
        print(i,end=" ")

print("\n")
print("val.clear()")
val.clear()
print("\n")
print_val()
print("EMPTY")
