def select():
    
    n = len(arr)
    for i in range(n):
        for j in range(i + 1, n):
            if arr[j] < arr[i]:
                arr[i], arr[j] = arr[j], arr[i]

    print("Sorted array:", arr)

    for i in range(n - 1, n - 6, -1):
        print(f"Top 5 Students Are --> {arr[i]}%")


def part(arr,l,h):
  
  piv=arr[h]
  i=l-1
  for j in range (l,h):
     if(arr[j]<=piv):
       i=i+1
       arr[i],arr[j]=arr[j],arr[i] 
  arr[i+1],arr[h]=arr[h],arr[i+1]
  return i+1


def qs(arr,l,h):
  
  if(l<h):
    piv = part(arr,l,h)
    qs(arr,l,piv-1)
    qs(arr,piv+1,h)


arr = [8,4,7,3,4,6,2]
print(arr)

a=int(input("Enter choice:\n1.Quick sort\n2.Select sort\n"))
  
if(a==1):
    qs(arr, 0, len(arr)-1)
    print(arr)
else:
    select()
