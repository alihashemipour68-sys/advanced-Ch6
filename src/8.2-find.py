def find_substring(st1,st2):
    if st1 in st2 or st2 in st1:
        return True
    else:
        return False

def main():
    while True:
        str1=input('plese enter sring 1:') 
        str2=input('plese enter sring 2:')
        print(find_substring(str1,str2))
        ch=input('are you continue?(y/n): ')
        if ch=='n':
            break
    print('the end.')

main()