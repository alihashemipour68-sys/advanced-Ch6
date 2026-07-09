import string
email_domain={"Gmail" : "gmail.com" ,"Yahoo" : "yahoo.com" , "Outlook" : "outlook.com" , "Hotmail" : "hotmail.com" , "iCloud" :"icloud.com"}

text="  ali@ @ali ali.Hp1..368@gmail.com Ali@Yahoo.com!  . A_Has#hemi68@outlook.com    ali@gmail@gmail.com Ali@yahoo1.com. alkgfgh.com \
      A_l#i_hp@yahoo.com 123Ali_hp@yahoo.com Ali.@yahoo.com .Ali@yahoo.com _Ali@yahoo.com Ali_@yahoo.com   "

unique_emails = set()

for sequ in text.split():
    sequ = sequ.strip().strip(string.punctuation)
    
    if sequ.count("@") != 1:
        continue
    
    local_part, domain_part = sequ.split("@")
    
    if not local_part or not domain_part:
        continue
        
    if domain_part.lower() not in email_domain.values():
        continue
        
    if ".." in local_part:
        continue
        
    if not local_part[0].isalnum():
        continue
        
    if local_part[-1] in "._":
        continue
        
    parts = local_part.replace("_",".").split(".")
    
    if not all(part.isalnum() for part in parts):
        continue
        
    unique_emails.add(sequ)

print(list(unique_emails))