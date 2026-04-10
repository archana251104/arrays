def createint():
    print("enter the elements of an array")
    l1=[]
    while True:
        try:
            n=int(input("enter the value: "))
            l1.append(n)
        except Exception as e:
            return l1
def duplicates(arr):
    i=0
    for j in range(0,len(arr)):
        arr[i] != arr[j]
        i=i+1
        arr[i] = arr[j]
    return i+1
arr=createint()
print("original array: ",arr)
k = duplicates(arr)
print("Removed duplicate array:", arr[:k])
print("Number of unique elements:", k)