name = input("Enter file:")
if len(name) < 1:
    name = "mbox-short.txt"
handle = open(name)

counts = dict()

for line in handle:
    line = line.rstrip()
    if not line.startswith("From "):
        continue
    words = line.split()
    email = words[1]
    counts[email] = counts.get(email, 0) + 1
    
max_count = 0
max_email = None
for email, count in counts.items():
    if count > max_count:
        max_count = count
        max_email = email
        
print(max_email, max_count)