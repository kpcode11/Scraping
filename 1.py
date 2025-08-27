states = ['maharashtra', 'goa', 'karnataka', 'telangana']
numbers = [2,4,6,'keshav']

# for state in states:
#     print(state)

# for num in numbers:
#     try:
#         print(num/2)
#     except:
#         print("Cannot divide string by number")
        
with open('filename.txt','w') as file:
    for num in numbers:
        try:
            result = num / 2
            file.write(f"\n{result}")
        except:
            file.write("\nCannot divide string by number")
            
            
    