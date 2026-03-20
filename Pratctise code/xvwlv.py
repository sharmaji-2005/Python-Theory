# def NameHasDoubleLetter(nameProvided):
#         nameProvided=list(nameProvided)
#         for a in range(len(nameProvided)):
#             if a+1<len(nameProvided):
#                 if nameProvided[a] == nameProvided[a+1]:
#                     return True
#             else:
#                 return False

# # print(NameHasDoubleLetter("Aaburcy"))

Alphabets=list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
# AlphabetsWithTheirCapitals={}
# for number in range(int(len(Alphabets)/2)):
#     AlphabetsWithTheirCapitals[Alphabets[number]]=Alphabets[number+26]
# print(AlphabetsWithTheirCapitals)
# AlphabetsWithTheirSmallers={}
# for number in range(int(len(Alphabets)/2),len(Alphabets)):
#     AlphabetsWithTheirSmallers[Alphabets[number]]=Alphabets[number-26]
# print(AlphabetsWithTheirSmallers)

# Alphabets=list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
# CapitalAlphabets=list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
# SmallAlphabets=list("abcdefghijklmnopqrstuvwxyz")

# def NameHasDoubleLetter(nameProvided):
#        nameProvided=list(nameProvided)
#        for a in range(len(nameProvided)):
#            if a+1<len(nameProvided):
#                if nameProvided[a] in CapitalAlphabets:
#                    if (nameProvided[a] == nameProvided[a+1]) or (AlphabetsWithTheirSmallers[nameProvided[a]]==nameProvided[a+1]):
#                        return True
#                if nameProvided[a] in SmallAlphabets:
#                    if (nameProvided[a] == nameProvided[a+1]) or (AlphabetsWithTheirCapitals[nameProvided[a]]==nameProvided[a+1]):
#                        return True
#            else:
#                return False
            
# print(NameHasDoubleLetter("AburcYy"))
