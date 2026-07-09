import re

def fa_to_en(text):
    for fa, en in zip('۰۱۲۳۴۵۶۷۸۹', '0123456789'):
        text = text.replace(fa, en)
    return text

text = """Contact us at support@mycompany.com or info@example.org for partnership inquiries.
Our main website is https://www.example.com and blog is available at blog.example.io
You can also reach our sales team: +1 (415) 555-0132 or +44 20 7946 0958 Iran local numbers:
Mobile: +989123456789
Phone: 0912-345-6789
Another: ۰۹۱۹۸۷۶۵۴۳۲۱
WhatsApp: +98 912 345 6789
Emails: john.doe@sub.domain.co.uk , contact.us@startup.vc , team+dev@company-name.net
Websites:
https://shop.example.co
www.test-domain.ir
api.service.dev
dev.to/username"""

text = fa_to_en(text)

# ایمیل
pattern_email = r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b"

# موبایل ایران (همه حالت‌ها)
pattern_iran_mobile = r'(?<!\d)(?:\+98|0098|98|0)?9\d{2}[\s\-]?\d{3}[\s\-]?\d{4}(?!\d)'

# شماره بین‌المللی عمومی
pattern_international = r'(?<!\d)\+\d{1,3}[\s\-.]?\(?\d{1,4}\)?[\s\-.]?\d{1,4}[\s\-.]?\d{1,9}(?!\d)'

# وبسایت (حتی بدون http)
pattern_web = r'(?<!@)(?<![\w.-])(?:https?:\/\/|www\.)?[a-zA-Z0-9-]+\.[a-zA-Z]{2,}(?:\/[^\s]*)?\b'

emails = re.findall(pattern_email, text)
iran_mobiles = re.findall(pattern_iran_mobile, text)
international_numbers = re.findall(pattern_international, text)
webs = re.findall(pattern_web, text)

print("Emails:", emails)
print("Iran Mobiles:", iran_mobiles)
print("International Numbers:", international_numbers)
print("Websites:", webs)