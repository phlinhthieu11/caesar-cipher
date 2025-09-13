def caesar(text, k):
    k = k % 26  
    result = ""
    for ch in text:
        if ch.islower():  
            P = ord(ch) - ord('a')
            C = (P + k) % 26
            result += chr(C + ord('a'))
        elif ch.isupper():  
            P = ord(ch) - ord('A')
            C = (P + k) % 26
            result += chr(C + ord('A'))
        else:  
            result += ch
    return result

#TEST
k = 31   #STT = 31
pt = "Thiều Phương Linh"
ct = caesar(pt, k)

print("Plaintext :", pt)
print("Ciphertext:", ct)
