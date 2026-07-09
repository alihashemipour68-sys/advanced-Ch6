def is_valid_password(password):
    # شرط ۱: طول حداقل ۸ کاراکتر
    # شرط ۲: فقط حروف و اعداد
    if len(password) < 8 or not password.isalnum():
        return False
    
    # شرط ۳: حداقل دو رقم
    digit_count = 0
    for char in password:
        if char.isdigit():
            digit_count += 1
            
    return digit_count >= 2

def main():
    while True:
        password = input('Please enter your password: ') 
        
        if is_valid_password(password):
            print('Valid password')
        else:
            print('Invalid password')
            
        ch = input('Do you want to continue? (y/n): ').lower()
        if ch == 'n':
            break
    print('The end.')

main()