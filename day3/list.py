# sum = 0; 
# # sum_1 = 1 
# # sum_2 = 2
# # sum3 = 3
# # sum4 = 4
# # sum5 = 5;
# # print(sum_1, sum_2,sum3)

# numsList = [1,2,3,4,5]
# # value         index
# # 1     ->      0 
# # 2     ->      1
# # 3     ->      2
# # 4     ->      3
# # 5     ->      4

# # print(numsList)
# # print(numsList[0])
# # print(numsList[2])
# # numsList.append(10)

# # print(numsList)

# # numsList[4] = 404
# # print(numsList)
# # numsList.remove(404)

# # print(numsList)
# # numsList.pop(2)

# # print(numsList)

# # print(len(numsList))

# sumLists = []

# for i in range(1,11):
#     sum+=i;
#     sumLists.append(i)
# sumLists.append(f"Sum is = {sum}")
# print(sum)

# print(sumLists)

gpas = [3.50, 3.80, 2.40, 4.00, 3.60, 3.73,4.00, 4.00, 3.90]

# print(gpas[0])
# print(gpas[1])
# print(gpas[2])
# print(gpas[3])
# print(gpas[4])
# print(gpas[5])
# print(len(gpas))

sum = 0;

for i in range(len(gpas)) :
    sum += gpas[i]

print(sum / len(gpas))