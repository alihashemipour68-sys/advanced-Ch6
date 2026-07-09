import string
Ch_Valid=string.ascii_letters+string.digits+string.punctuation[13]+string.punctuation[21]
#--------------------------------------------------------------------------------

# text="ali@gmail.com @ali @ali.com A@yahoo.com ali dfghsj@.com ail.com Ali@lila@l.com Ali@lil.al.com 123Ali.hp@gmail.com ali.hp1368@gmail.com Ali&Gh@gmail.com"

# text="alpha beta randomtext sample123 contact@domain.com foo bar x9y8z hello.world@test-mail.org lorem ipsum\
# data user_01@sub.site.net test.user+lab@gmail.com\
# noise abc@@wrong.com something user@domain\
# end admin-77@mycompany.io zz yy xx"

text="Hello world! You can reach the team at john.doe@gmail.com for general inquiries.\
For technical issues, please contact support@company.co.uk or our automated bot at tech+alerts@service.io.\
Please ignore these invalid strings: user@com, admin@.net, and me@site..com. Also, don't get confused\
by test@@https://www.google.com/search?q=google.com or a random string like emailaddress.com.\
However, a valid one like info@domain.ninja should be captured. Let's see if the program works!"
#--------------------------------------------------------------------------------
list=[]
for i in range(len(text)):
    if text[i].isspace() :
        list.append(i)
                
# print(f'list is {list}')
#--------------------------------------------------------------------------------
list2=[]
for i in range(len(list)-1):
    list2.append(text[list[i]+1:list[i+1]])
list2.append(text[0:9])
list2.append(text[list[-1]:len(text)])

print(f'list2 is All seperated sequnce: {list2}')
#--------------------------------------------------------------------------------
list3=[]
for sequ in list2:
    count=0
    for st in sequ:
         if st=='@':
            count+=1
    if count==1:
            list3.append(sequ)

print(f'list3 is All sequnce with @: {list3}')
#--------------------------------------------------------------------------------
list4=[]
for sequ in list3:
    for i in range(1,len(sequ)):
         if sequ[i]=='@' and sequ[0]!='@' and sequ[i+1]!='.':
            list4.append(sequ)
print(f'list4 is sequnce with @ next or previuse valid: {list4}')

#--------------------------------------------------------------------------------
list5=[]
for sequ in list4:
    count=0
    for st in sequ:
         if st=='.':
            count+=1
    if count>0:
         for i in range(1,len(sequ)):
             if sequ[i]=='@':
                    temp=0
                    for j in range(i,len(sequ)):  
                       if sequ[j]=='.':
                            temp+=1
                    if temp==1:
                        list5.append(sequ) 
                            
print(f'list5 is sequnce with . next or previuse valid: {list5}')
#--------------------------------------------------------------------------------
list6=[]
for sequ in list5:
    count=0
    for st in sequ:
         if st not in Ch_Valid or sequ[0].isdigit():
            count+=1
    if count==0:
            list6.append(sequ) 

print(f'list6 is Final list with valid Character: {list6}')
#--------------------------------------------------------------------------------
