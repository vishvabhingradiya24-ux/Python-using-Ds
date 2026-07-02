blacklist_emails = ["abc@yahho.com", "xyx@fake.com", "pqr@xyz.com"]
incoming_email = "xyx@fake.com"

is_spam = False
for email in blacklist_emails:
    if email == incoming_email:
        is_spam = True
        break

if is_spam:
    print("Blocked")
else:
    print("Safe")