from random import choice

def generator():
    ls = ["U", "U", "U", "U", "L", "L", "L", "D", "D", "S"]
    code = ""
    ch = choice(ls)
    code += ch
    # print(code)
    ls.remove(ch)

    while ls:
        next_ch = ["U", "L", "D", "S"]
        # print(next_ch)

        back_ch = code[-1]
        next_ch.remove(back_ch)

        ch = choice(next_ch)
        if ch not in ls:
            return False
        code += ch
        ls.remove(ch)
    return code

def main():
    while True:
        code=generator()
        if code!=False:
            print(code)
            break
main()
'''

def main():
    n = 10
    for i in range(n):
        code = generator()
        print(code)

main()
        
'''