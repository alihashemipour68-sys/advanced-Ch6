while True:

        code=input('vared kon:')

        if code.startswith('Pom') and code.endswith('PcM') and len(code)==16 and code.isalnum():
            
                print(f'this {code} is valid')

        elif not(code.startswith('Pom')):
                print(f'this {code} is notvalid and Pom is None. ')
        elif not(code.endswith('PcM')):
                print(f'this {code} is notvalid and PcM is None. ')
        elif not(len(code)==16):
                print(f'this {code} is notvalid and len(code) is None. ')
        elif not(code.isalnum()):
                print(f'this {code} is notvalid and isalnum is None. ')

        
        ch=input('Are you Continue?(y/n)')
        if ch=='n':
                break
        
print('the end')
