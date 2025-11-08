text = "X-DSPAM-Confidence:    0.8475"
pos = text.find(":")
num_str = text[pos+1:]
num_str = num_str.strip()
num_val = float(num_str)

print(num_val)