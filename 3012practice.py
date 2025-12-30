#No. with max occurrence========================================================
# n = input("enter a no.: ")
# max_count = 0
# digit = 0
# for i in n:
#     count = n.count(i)
#     if count > max_count:
#         max_count = count
#         digit = i
# print("No. with max occurrence: ",digit)





#COUNT THE SPECIAL CHARACTERS IN GIVEN DATA=====================================
# s = input("enter the data: ")
# count = 0
# for ch in s:
#     if not ch.isalnum():  
#         count += 1
 
# print(count)







#==========sum of digits of products of max card given==============================
# list1 = list(map(int, input("Enter numbers: ").split()))
# def fun(list1):
#     list1.sort()
#     max1 = list1[-1]
#     max2 = list1[-2]
#     product = max1 * max2
#     print("Maximum product:", product)
#     digit_sum = 0
#     for d in str(product):
#         digit_sum += int(d)
#     print("Sum of digits of maximum product:", digit_sum)
# fun(list1)









#FIND THE KEY WITH MIN VALUE IN DICT=====================================================
# def min_value_key(d):
#     min_key = min(d, key=d.get)
#     return min_key
# data = {'a': 20, 'b': 10, 'c': 30}
# print(min_value_key(data))







#sort a dict by keys or values in asc. or desc. order=====================================================
# data = {'c': 3, 'a': 1, 'b': 2}
# sorted_dict = dict(sorted(data.items()))
# print(sorted_dict)

# sorted_dict2 = dict(sorted(data.items(), reverse=True))
# print(sorted_dict2)
