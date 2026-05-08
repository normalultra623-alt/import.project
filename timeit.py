# import random 
# import timeit

# number=[random.uniform(1,10000) for _ in range(1000)]

# def max_sort(lst):
#     temp=lst.copy()
#     temp.sort()
#     return temp[-1]

# def max_algorithm(lst):
#     maximum=float('-inf')

#     for num in lst:
#         if num>maximum:
#             maximum=num

#     return maximum

# time1=timeit.timeit(lambda:max_sort(numbers),number=1000)
# time2=timeit.timeit(lambda:max_algorithm(numbers),number=1000)

# print("Sort üsulu:",time1)
# print("Alqoritm üsulu",time2)




# import time

# start=time.time()

# text = 'I live in New York'
# textreverse = text[::-1]
# vowels = 'aeiuo'
# result = ''

# for char in textreverse:
#     if char not in vowels:
#         result += char
# print(result)

# end=time.time()

# print("İşləmə müddət:",end-start,"saniye")