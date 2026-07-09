while True:
        code=input('Enter your Takhfif Code:')
        if code.startswith('Pom') and code.endswith('PcM') and 16<len(code)<19 and code.isalnum():            
                temp=code.removeprefix("Pom").removesuffix("PcM")
                print(temp)
                if temp.isalnum():
                    count_upp=0
                    count_Low=0
                    count_Dig=0
                    for ch in temp:
                        if ch.isupper():
                            count_upp+=1
                    for ch in temp:
                        if ch.islower():
                            count_Low+=1
                    for ch in temp:
                        if ch.isdigit():
                            count_Dig+=1
                    if count_upp==4 and count_Low==3 and 2<count_Dig<6:
                         def sensetive(pw):
                            for i in range(len(pw)-1):
                                a, b = pw[i], pw[i+1]
                                if a.islower() and b.islower():
                                    return True
                                if a.isupper() and b.isupper():
                                    return True
                                if a.isdigit() and b.isdigit():
                                    return True
                            return False

                         if sensetive(temp):
                                print(f'this {code} is Not valid')
                         elif not(sensetive(temp)):
                                print(f'this {code} is valid')         
        ch=input('Are you Continue?(y/n)')
        if ch=='n':
                break
        
print('the end')
    