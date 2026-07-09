def repeate_string(str1,str2):
    count=0
    start=str1.find(str2,0)
    for i in range(0,len(str1),len(str2)):
            start=str1.find(str2,start+i)
            if start!=-1:
                count+=1
            else:
                 break
    return count

string1=input('enter string 1: ')
string2=input('enter string 2: ')

x=repeate_string(string1,string2)

print(x)
