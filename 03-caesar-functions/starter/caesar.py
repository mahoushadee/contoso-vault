def shift_char (character:str, key:int)->str:
    if not character.isalpha():
        return character
    base: int = ord("A") if character.isupper() else ord("a")
    return chr ((ord(character)-base+key) % 26 + base)

# print(shift_char("A", 3))
# print(shift_char("z", 1))
# print (shift_char("Y", 29))
# print (shift_char("c", -3))
# print (shift_char("7", 5))
# print (shift_char(" ", 3))


def encrypt (message:str ,key:int)->str:
    result:str = ""
    for character in message:
        result += shift_char(character,key)
    return result

# print (encrypt("Meet at Contoso HQ!", 3))
# print (encrypt("Contoso HQ", -1))
# print (encrypt("Contoso HQ", 52))

def decrypt (ciphertext:str,key:int)->str:
    return encrypt (ciphertext, -key)

# print(decrypt("Phhw dw Frqwrvr KT!", 3))
# print(decrypt("Cheud crqh 42, urrp 7.", 29))

message:str =input("Message: ")
key:int = int(input("Key: "))

ciphertext:str = encrypt(message,key)
print("Ciphertext: ",ciphertext)

plaintext:str = decrypt(ciphertext,key)
print ("Plaintext: ",plaintext)

assert plaintext==message
