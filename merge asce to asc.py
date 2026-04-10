# constraints  :  0 <= len(arr1),len(arr2) <= (10)**5 
# the given two array will be sorted in ascending order
# arr1=[5,5,3,1]            arr2=[10,1,1,1,0]
# resultant arr=[0,1,1,1,1,3,5,5,10]


#wap to merge the given two ascending sorted array in ascending array without taking 3rd memory
def createint():
    print("enter the elements into the array to be created:")
    array=[]
    while True:
        try:
            n=int(input("enter the val1: "))
            array.append(n)
        except Exception as e:
            return array
def mergedesctoasc(arr1,arr2):
    i,j=0,0
    n1=len(arr1)
    n2=len(arr2)

    while j<n2:
        if i<n1 and arr1[i]<arr2[j]:
            i+=1
        else:
            arr1.insert(i,arr2[j])
            j+=1
            i+=1
        
    
print("enter the array 1: ")
arr1=createint()
print("enter array 2: ")
arr2=createint()
mergedesctoasc(arr1,arr2)
print("array1: " ,arr1)
print("array2: " ,arr2)
