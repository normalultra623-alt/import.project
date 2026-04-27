# try:
#     animals = input('Heyvanlari girin: ').split(',')

#     animals = [animal.strip() for animal in animals if animal.strip()]

#     prices = { 'inek': 500, 'toyuq': 50, 'qoyun': 120, 'at': 900, 'keci': 210 }

#     total = 0

#     for animal in animals:
#         try:
#             total += prices[animal]
#         except KeyError:
#             print(f"Xeta: '{animal}' tapilmadi, ignore edildi")

#     print('Umumi qiymet:', total)

# except Exception as e:
#     print('Gozlenilmeyen xeta bash verdi:', e)



# class AnimalCountError(Exception):
#     pass



# try:
#     prices = {'inek': 500, 'toyuq': 50, 'qoyun': 120, 'at': 900, 'keci': 210}
#     animals = input("Heyvanlari girin: ").split(', ')

#     if not 3 < len(animals) < 10:
#         raise ValueError("Heyvanlar 3 ile 10 arasinda olmalidir")

#     total = sum(map(lambda animal: prices[animal], animals))
#     print("Umumi qiymeti:", total)

# except KeyError as error:
#     print("Olmayan bir heyvan girdiniz. Xeta sebebi:", error)

# except Exception as error:
#     print("Bilinmeyen bir xeta bas verdi. Xeta:", error)