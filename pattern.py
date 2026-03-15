#1st method
for j in range(1,5):
    print('*' *j)
for j in range(5,0,-1):
    print('*' *j)
#2nd method    
n=int(input("Enter the anchor value : " ))
t=(2*n)-1
for i in range(t+1):
    if i<(n+1):
        print('*'*i)
    else:
        print('*'*(t+1-i))

'''for i in range(5):
    for j in range(i):
        if j==(i-1):
            print('*')
        else:
            print(" ")'''
             
              
        
    
