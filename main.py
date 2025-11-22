import random


# 1-masala: 
print("1-masala:", random.randint(1, 100))


# 2-masala: 
print("2-masala:", random.random())


# 3-masala: 
lst = [10, 20, 30, 40, 50]
print("3-masala:", random.choice(lst))


# 4-masala: 
print("4-masala:", random.randrange(2, 51, 2))


# 5-masala:
numbers = [random.randint(1, 100) for _ in range(5)]
print("5-masala:", numbers)


# 6-masala: 
lst2 = [1, 2, 3, 4, 5]
random.shuffle(lst2)
print("6-masala:", lst2)


# 7-masala:
print("7-masala:", random.sample(range(1, 11), 3))


# 8-masala: 
print("8-masala:", random.choice(["yutdingiz", "yutqazdingiz"]))


# 9-masala: 
nums = list(range(100, 201, 5))
print("9-masala:", random.choice(nums))


# 10-masala: 
print("10-masala:", random.choice(["qizil", "yashil", "ko'k"]))


















































