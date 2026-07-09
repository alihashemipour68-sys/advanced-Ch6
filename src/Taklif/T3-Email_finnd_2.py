#--------------------------------------------------------------------------------------------------------------------------------
import string
email_domain={"Gmail" : "gmail.com" ,"Yahoo" : "yahoo.com" , "Outlook" : "outlook.com" , "Hotmail" : "hotmail.com" , "iCloud" :"icloud.com"}

text="  ali@ @ali ali.Hp1..368@gmail.com Ali@Yahoo.com!  . A_Has#hemi68@outlook.com    ali@gmail@gmail.com Ali@yahoo1.com. alkgfgh.com \
      A_l#i_hp@yahoo.com 123Ali_hp@yahoo.com Ali.@yahoo.com .Ali@yahoo.com _Ali@yahoo.com Ali_@yahoo.com   "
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
    if domain_part.lower() in email_domain.values():
        list4.add(sequ)
print(f'list4 is valid domain: {list4}')
#--------------------------------------------------------------------------------------------------------------------------------
list5=set()
for sequ in list4:
    local_part=sequ.split("@")[0]
    if local_part.find("..")==-1 :
       if (local_part[0] in string.ascii_letters) and (local_part[-1] not in "._"):
           list5.add(sequ)

print(f'list5 is valid local_patr1: {list5}')
#--------------------------------------------------------------------------------------------------------------------------------
list6=set()
for sequ in list5:
    local_part=sequ.split("@")[0]
    local_part_seperat=local_part.replace("_",".").split(".")
    if all(part.isalnum() for part in local_part_seperat):
        list6.add(sequ)
print(f'list6 is valid local_patr2: {list6}')
#--------------------------------------------------------------------------------------------------------------------------------



