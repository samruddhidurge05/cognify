#Task: Email Validator
def is_valid_email(e):
    if '@' not in e :
        return False
    
    parts=e.split('@')
    if len(parts)!=2:
        return False
    
    username=parts[0]
    domain=parts[1]

    if username=="" or domain=="":
        return False

    if '.' not in domain:
        return False
    
    return True     



email=input("enter the email address(username@domain.com):")
if is_valid_email(email):
    print("valid email address")
else:
    print("invalid email address")