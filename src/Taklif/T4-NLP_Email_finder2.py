import re

def extract_info(text):
    # الگوی آدرس ایمیل
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    
    # الگوی وب‌سایت (شامل http، https و www)
    url_pattern = r'https?://(?:[-\w.]|(?:%[\da-fA-F]{2}))+|www\.[-\w.]+\.[a-z]{2,}'
    
    # الگوی شماره تلفن (فرمت‌های بین‌المللی و استاندارد لاتین)
    phone_pattern = r'\+?\d{1,3}[-.\s]?\(?\d{1,3}?\)?[-.\s]?\d{3,4}[-.\s]?\d{4}'

    # استخراج موارد
    emails = re.findall(email_pattern, text)
    urls = re.findall(url_pattern, text)
    phones = re.findall(phone_pattern, text)

    return {
        "Emails": emails,
        "Websites": urls,
        "Phone Numbers": phones
    }

# متن نمونه برای تست
# sample_text = """
# Hello, you can contact us at support@example.com or info.office@company.org.
# Visit our website at https://www.example.com or http://blog.site.net for more info.
# Call us at +1-555-0199 or (123) 456-7890.
# """
sample_text = """Contact us at support@mycompany.com or info@example.org for partnership inquiries.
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


# اجرای تابع و نمایش نتایج
results = extract_info(sample_text)

for key, values in results.items():
    print(f"{key}: {values}")