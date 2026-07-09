def check_pass(passw):
    if passw.__len__()>=8 and passw.isalnum():
        temp_dig=0
        for st in passw:
            if st.isdigit():
                temp_dig+=1
        if temp_dig>1:
                    print('valid password')
        else:
            print('invalid password')
    else:
        print('invalid password')

def main():
    while True:
        password=input('plese enter your password: ') 
        check_pass(password)
        ch=input('are you continue?(y/n): ')
        if ch=='n':
            break
    print('the end.')

main()

