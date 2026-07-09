# A
for i in range(1,6):
    for j in range(1,5):
        if j==1 or (i==1 or i==3) or j==4:
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print() 
print()
#B
for i in range(1,6):
    for j in range(1,5):
        if j==1 or(i==1 or i==3 or i==5)and j<4 or j==4 and i not in (1,3,5):
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#C
for i in range (1,6):
    for j in range(1,5):
        if j==1 or (i==1 or i==5):
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#D
for i in range(1,6):
    for j in range (1,5):
        if j==1 or(i==1 or i==5) and j<4 or j==4 and i not in(1,5): 
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#E
for i in range (1,6):
    for j in range (1,5):
        if j==1 or (i==1 or i==3 or i==5):
            print('*',end=' ')
        else :
            print(' ',end=" ")
    print()
print()

#F
for i in range(1,6):
    for j in range (1,5):
        if j==1 or (i==1 or i==3):
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#G
for i in range(1,6):
    for j in range (1,5):
        if j==1 or (i==1 or i==5) or j==4 and i>2  or j==3 and i==3:
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#H
for i in range (1,6):
    for j in range (1,5):
        if i==3 or (j==1 or j==4):
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#I
for i in range (1,6):
    for j in range (1,6):
        if j==3 or (i==1 or i==5):
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#J
for i in range (1,6):
    for j in range (1,6):
        if j==4 or i==1 or i==5 and (j==3 or j==2) or i==4 and j==2:
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#K
for i in range (1,7):
    for j in range (1,5):
        if j==1  or i==3 and j==2 or i==2 and j==3 or i==1 and j==4 or i==4 and j==2 or i==5 and j==3 or i==6 and j==4:
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#L
for i in range (1,6):
    for j in range (1,5):
        if j==1 or i==5:
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#M
for i in range (1,6):
    for j in range (1,8):
        if j==1 or j==2 and i==2 or j==3 and i==3 or j==7 or j==6 and i==2 or j==5 and i==3 or j==4 and i==4:
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#N
for i in range (1,6):
    for j in range (1,6):
        if j==1 or j==2 and i==2 or j==3 and i==3 or j==4 and i==4 or j==5:
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#O
for i in range (1,6):
    for j in range (1,7):
        if i==1 and j in (3,4) or i==2 and j in (2,5) or i==3 and j in (2,5)  or i==4 and j in (3,4):
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#P
for i in range (1,7):
    for j in range (1,5):
        if j==1 or i==1 and j in (2,3) or j==4 and i in (2,3) or i==4 and j in (2,3):
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#Q
for i in range (1,9):
    for j in range (1,8):
        if i==1 and j in (3,4) or i==2 and j in (2,5) or i==3 and j in (2,5)  or i==4 and j in (3,4) or i==3 and j==4 or i==4 and j==5 or i==5 and j==6 or i==6 and j==7:
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#R
for i in range (1,7):
    for j in range (1,6):
        if j==1 or i==1 and j in (2,3) or i==2 and j==4 or i==3 and j in (2,3)or i==4 and j==2 or i==5 and j==3 or i==6 and j==4 or i==7 and j==5:
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#S
for i in range (1,10):
    for j in range (1,7):
        if i==1 or j==1 and i in (2,3) or i==4 and j in (1,2,3,4,5,6) or j==6 and i in (5,6) or i==7 and j in (1,2,3,4,5,6):
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#T
for i in range (1,6):
    for j in range (1,6):
        if i==1 or j==3 and i in (1,2,3,4):
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#U
for i in range (1,7):
    for j in range (1,8):
        if j==1 and i<5 or i==5 and j==2 or i==6 and j in (3,4,5) or i==5 and j==6 or j==7 and i in (1,2,3,4):
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#V
for i in range (1,6):
    for j in range (1,8):
        if i==1 and j in (1,7) or i==2 and j in (2,6) or i==3 and j in (3,5) or i==4 and j==4:
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#W
for i in range (1,7):
    for j in range (1,8):
        if i==1 and j in (1,7) or i==2 and j in (1,7) or i==3 and j in (1,4,7) or i==4 and j in (1,3,5,7) or i==5 and j in (1,2,6,7) or i==6 and j in (1,7):
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#X
for i in range (1,6):
    for j in range (1,6):
        if i==1 and j in (1,5) or i==2 and j in (2,4) or i==3 and j==3 or i==4 and j in (2,4) or i==5 and j in (1,5):
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#Y
for i in range (1,6):
    for j in range (1,6):
        if i==1 and j in (1,5) or i==2 and j in (2,4) or i==3 and j==3 or j==3 and i in (4,5,6):
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()

#Z
for i in range (1,6):
    for j in range (1,6):
        if i==1 and j in (1,2,3,4,5) or i==2 and j==4 or i==3 and j==3 or i==4 and j==2 or i==5 and j in (1,2,3,4,5):
            print('*',end=' ')
        else :
            print(' ',end=' ')
    print()
print()
