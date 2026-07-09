from random import choice

def generator():
    ls = ["U", "U", "U", "U", "L", "L", "L", "D", "D", "S"]
    code = ""
    ch = choice(ls)
    code += ch
    ls.remove(ch)
    while ls:
        back_ch=code[-1]
        next_ch=choice(ls)

        if next_ch!=back_ch:
            code+=next_ch
            ls.remove(next_ch)

        elif next_ch==back_ch :
            next_ch=["U", "L", "D", "S"]
            next_ch.remove(back_ch)
            next_ch=choice(next_ch)
            code+=next_ch

            if next_ch in ls:
                  ls.remove(next_ch)
            else:
                return False

    return code
def main():
    count=0
    while True:
            code=generator()
            count+=1
            if code!=False:
                print(f'final-------{code} and number of Try is {count}.')
                break
main()


    
