def createintarr():
    arr = []
    while True:
        s = input("Enter a number : ")
        if s == "":
            break
        n = int(s)
        arr.append(n)
    return arr

# Create the array
res = createintarr()

# Extract even numbers
even_numbers = [num for num in res if num % 2 == 0]

# Print result
print("Even numbers in the array:", even_numbers)