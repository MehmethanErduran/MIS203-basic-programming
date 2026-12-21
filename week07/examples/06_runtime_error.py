puanlar_dict = {"A": 40, "B": 85, "C": 30}

puanlar_list = [40, 85, 30]



# for k, v in puanlar_dict.items():
    # if v < 50:"""  """
#         del puanlar_dict[k]        

# print(puanlar_dict)
        
    
    

for p in puanlar_list:
    if p < 50:
        puanlar_list.remove(p)

print(puanlar_list)  
    
    
    
    
    
    
        
        

# # DOĞRU YÖNTEM: Anahtarların kopyası (list) üzerinden dönmek veya comprehension kullanmak
for k in list(puanlar_dict.keys()):
    if puanlar_dict[k] < 50:
        del puanlar_dict[k]






    