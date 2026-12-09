#x=5
#y=3

#add
#total=x+y
#print ("Total : "total)

#how do i implement my own addition function
# officially renaming "add" to "apple"

#def apple(x,y):
    #total = x + y

#print ("total:",total)\

# def apple (x,y): (x & y are parameters)
#       z = x + y
#       return z

# apple (5,3)
# total = apple (5,3)

# NOTE : define (def) is NOT THE SAME as running

 

#substract
#difference=x-y
#print (difference)
#Q : can we substract using addition?
#difference=x+ (-y)

#multiply
#product=x*y
#Q : can we multiply using addition
# 5 * 3=15
# 5+5+5=15

#product = 0
#for i in range(y):
# product += x (product=product + x)

# product = 0
# 1 - product = 0 + 5 = 5
# 2 - product = 5 + 5 = 10
# 3 - product = 10 + 5 = 15

#print ("Product : ",product)

#def add_booking_fee(fare: int) -> int:
 #   total: int = fare + 150
  #  return total
#add_booking_fee(2400)
#print("Total:", add_booking_fee(2400))

#def add_tax(fare: int) -> int:
   # fare += 100
#print("Total:", add_tax(900))

#ALPHABET_SIZE = 26

#message: str = (input ("Message : "))
#key: int = int (input ("Key : "))

#def shift_char (character: str, key:int)-> str: ...


# let's define a function for encryption
#def encrypt(message:str,key:int) -> str:
#    ciphertext :str = ""
#   for character in message:
#        shift_char(character,key)
        #if "A" <= character <= "Z":
        #    shifted :int = ord (character) + key
        #    if shifted > ord ("Z"):
        #        shifted -= ALPHABET_SIZE
        #    ciphertext += chr(shifted)
        #else :
        #    ciphertext += character
#    return ciphertext

#ciphertext :str = encrypt (message,key)
#print ("Ciphertext : ",ciphertext)

#plaintext :str = encrypt(ciphertext,-key)
#print ("Plaintext : ",plaintext)

# NOTE : TAKE HOME 

ALPHABET_SIZE = 26

message:str = input ("Message : ")
key:int = int(input("key : "))

def shift_char (character:str,key:int)-> str:
    if "A" <= character <= "Z":
        first: int = ord ("A")
        last: int = ord ("Z")
    elif "a" <= character <= "z":
        first = ord ("a")
        last = ord ("z")
    else:
        return character

    shifted: int = ord (character)+key
    if shifted > last:
        shifted -= ALPHABET_SIZE
    if shifted < first:
        shifted += ALPHABET_SIZE
    return chr(shifted)

# print (shift_char("A",3))
# print (shift_char("z", 1))
# print (shift_char("Y", 25))
# print (shift_char("c", -3))
# print (shift_char("7", 5))
# print (shift_char(" ", 3))

def encrypt (message:str,key:int)->str:
    ciphertext:str = ""
    for character in message:
        ciphertext += shift_char(character,key)
    return ciphertext

# print (encrypt("Meet at Contoso HQ!", 3))
# print (encrypt("Contoso HQ", 25))
# print (encrypt("Contoso HQ", 0))

def decrypt (ciphertext:str,key:int)->int:
    plaintext:str = encrypt(ciphertext,-key)
    return plaintext

# print (decrypt("Phhw dw Frqwrvr KT!", 3))
# print (decrypt("Ydaqz ynmd 42, qnnl 7.", 25))

ciphertext:str = encrypt(message,key)
print ("Ciphertext : ",ciphertext)

plaintext:str = decrypt(ciphertext,key)
print ("Plaintext : ", plaintext)

assert plaintext== message







