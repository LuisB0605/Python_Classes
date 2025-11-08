# Use the file name mbox-short.txt as the file name
fname = input("Enter file name: ")

try:
    fhand = open(fname)
except:
    print("File cannot be opened:", fname)
    quit()

count = 0
total = 0

for line in fhand:
    if not line.startswith("X-DSPAM-Confidence:"):
        continue
    pos = line.find(':')
    number = float(line[pos+1:].strip())
    total = total + number
    count = count + 1

if count > 0:
    average = total / count
    print("Average spam confidence:", average)
else:
    print("No lines with X-DSPAM-Confidence found.")