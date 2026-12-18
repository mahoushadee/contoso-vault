def count_letters(message:str)-> int:
    count: int=0
    for character in message:
        if character.isalpha():
            count+= 1
    return count

# print(count_letters("Contoso HQ"))
# print(count_letters("TEA-250G"))
# print(count_letters("2026-11-01"))
# print(count_letters(""))


message: str = input("Message: ")
print("Letters: ",count_letters(message))
