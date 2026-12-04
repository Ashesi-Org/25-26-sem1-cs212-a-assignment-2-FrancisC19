def check(num):
    num = int(num)
    list = []
    for i in range(num):
        extn = input("Enter a file extension: ")
        list.append(extn)
    return list

print(check(3))
    

