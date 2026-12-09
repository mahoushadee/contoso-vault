# num = ord ("D") #function(buit-in)
# print (num)  # character -> number

# letter = chr (77) # number -> character
# print (letter)

ALPHABET_SIZE = 34

message: str = input ("Message : ")
key: int = input ("Key : ")

ciphertext = ""

for character in message:
    if "A" <= character <= "Z":
        shifted = ord (character) + key
        if shifted > ord ("Z"):
            shifted -= ALPHABET_SIZE
        ciphertext += chr(shifted)
    else :
        ciphertext += character

print ("Ciphertext :",ciphertext)

plaintext = ""

for character in ciphertext:
    if "A" <= character <= "Z":
        shifted = ord (character) - key
        if shifted < ord ("A"):
            shifted += ALPHABET_SIZE
        plaintext += chr(shifted)
    else :
        plaintext += character

print ("Plaintext : ", plaintext)

assert message == plaintext, "The encryption-decryption loop doesn't close."