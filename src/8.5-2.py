def is_exist_in(str1,str2):
    a=str1.split()
    b=str2.split()
    c=a+b
    temp={}
    
    for i in range(len(b)):
        temp[b[i]]=c.count(b[i])-1

    return temp

string1=input('enter string 1: ')
string2=input('enter string 2: ')

print(is_exist_in(string1,string2))

# temp={}
# temp.update()
# print(dir(temp))


# str1='ali hp 1368'
# str2='fg hp 1368'
# x=str1.split()
# y=str2.split()
# z=x+y
# a=(z).count(y[0])
# b=(z).count(y[1])
# c=(z).count(y[2])
# print(a)
# print(b)
# print(c)

    