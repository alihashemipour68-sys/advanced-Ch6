#--------------------------------------------------------------------------------------------------------------------------------
import string

text="  ali@ @ali ali.Hp1..368@gmail.com Ali@Yahoo.com!  . .A_Hashemi68@outlook.com    ali_@gmail.com Ali@yahoo1.com. alkgfgh.com \
      A_l#i_hp@yahoo.com 123Ali_hp@yahoo.com Ali.@yahoo.com Ali+HP@yahoo.com Ali@scu.ac.ir Ali_@yahoo.com   "
#--------------------------------------------------------------------------------------------------------------------------------

list1=text.split()
print(f'list1 is All of Them: {list1}')
#--------------------------------------------------------------------------------------------------------------------------------
list2=set()
for sequ in list1:
    if sequ.count("@")==1:
        list2.add(sequ.lower())
print(f'list2 is All of with one @: {list2}')
#--------------------------------------------------------------------------------------------------------------------------------
list3=set()
for sequ in list2:
    local_part=sequ.split("@")[0]
    domain_part=sequ.split("@")[1]
    if local_part!='' and domain_part!='':
        list3.add(sequ)
print(f'list3 is Not Empty local and domain: {list3}')
#--------------------------------------------------------------------------------------------------------------------------------
list4=set()
for sequ in list3:
    sequ = sequ.strip().strip(string.punctuation)
    domain_part=sequ.split("@")[1]
    domain_part_seperat=domain_part.split(".")
    if all(part.isalpha() for part in domain_part_seperat):
        list4.add(sequ)
print(f'list4 is valid domain: {list4}')
#--------------------------------------------------------------------------------------------------------------------------------
list5=set()
for sequ in list4:
    local_part=sequ.split("@")[0]
    if local_part[0].isalpha():
           list5.add(sequ)
print(f'list5 is valid local_patr1: {list5}')
#--------------------------------------------------------------------------------------------------------------------------------
list6=set()
for sequ in list5:
    local_part=sequ.split("@")[0]
    local_part=local_part.replace("+",".")
    local_part_seperat=local_part.replace("_",".").split(".")
    if all(part.isalnum() for part in local_part_seperat):
        list6.add(sequ)
print(f'list6 is valid local_patr2: {list6}')
#--------------------------------------------------------------------------------------------------------------------------------



