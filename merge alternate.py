#wap to merge the given two integer arrays at alternate indexes
# constraints  :  0 <= len(arr1),len(arr2) <= (10)**5 
# arr1=[10,10,20,30,40]      arr2=[1,2,3,4,5,6,7,8,9]
# resultant arr = [10,1,10,2,20,3,30,4,40,5,6,7,8,9]
#wap to add two arrays append
def createint():
    print("enter the elements into the array to be created:")
    array=[]
    while True:
        try:
            n=int(input("enter the val1: "))
            array.append(n)
        except Exception as e:
            return array
def mergealternate(arr1,arr2):
    res=[]
    i,j=0,0
    n1,n2=len(arr1),len(arr2)
    for k in range(0,(n1+n2)):
        if i<n1 and k%2 == 0:
            res.append(arr1[i])
            i+=1
        elif j<n2 and k%2 != 0:
            res.append(arr2[j])
            j+=1
        else:
            if i<n1:
                res.append(arr2[j])
                i+=1
            elif j<n2:
                res.append(arr2[j])
                j+=1
    return res         
print("enter the array 1: ")
arr1=createint()
print("enter array 2: ")
arr2=createint()
res=mergealternate(arr1,arr2)
print("array1: " ,arr1)
print("array2: " ,arr2)
print("merged array",res)

