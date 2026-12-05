A=[[1,2,3,4],
   [5,6,7,8]]
B=[[2,3,5,6], 
   [5,3,4,2]]
rows=len(A)
cols=len(B[0])
result=[]
for i in range(rows):
    row=[]
    for j in range(cols):
        row.append(A[i][j]+B[i][j])
    result.append(row)
for row in result :
    print(row)       
