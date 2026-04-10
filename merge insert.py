#wap to add two arrays insert
def createint():
    print("enter the elements into the array to be created:")
    array=[]
    while True:
        try:
            n=int(input("enter the val1: "))
            array.append(n)
        except Exception as e:
            return array
print("enter the array 1: ")
arr1=createint()
print("enter array 2: ")
arr2=createint()
for i in range(0,len(arr2)):
    arr1.insert(len(arr1),arr2[i])
print("array1: " ,arr1)
print("array2: " ,arr2)
