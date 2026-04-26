import re

def extract_phone_numbers(text):
    pattern = r"(?:\+91[\-\s]?)?[6-9]\d{9}"
    return re.findall(pattern, text)

def extract_emails(text):
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return re.findall(pattern, text)

def main():
    text = "My phone number is 9876543210 and email is test123@gmail.com"

    print("Original String:", text)
    print("Uppercase:", text.upper())
    print("Lowercase:", text.lower())

    phone_numbers = extract_phone_numbers(text)
    emails = extract_emails(text)

    print("Phone Numbers:", phone_numbers)
    print("Emails:", emails)

if __name__ == "__main__":
    main()