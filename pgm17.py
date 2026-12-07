import re
def checksum(invoice):
    return True
invoice = input()
pattern = r'^INV-(\d{4})(\d{2})-(\d{6})$'
match = re.match(pattern, invoice)
if match:
    year = match.group(1)
    month = int(match.group(2))
    serial = match.group(3)
    if 1 <= month <= 12 and checksum(invoice):
        print("Valid Invoice")
    else:
        print("Invalid Invoice")
else:
    print("Invalid Invoice")