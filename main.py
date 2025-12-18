list_1 = ["a", "b", "c", "d"]
list_2 = ["e", "a", "d", "f"]


def common_elements(list1, list2):
    common = []
    for i in list1:
        for j in list2:
            if i == j:
                common.append(j)
    return common


print("Output for Q1. : ")
print(common_elements(list_1, list_2))
print("-------------------------------------------")

sentence = "abba"
sentence1 = "121121"


def mirror_string(string):
    reversed_string = string[::-1]
    if string == reversed_string:
        return True
    else:
        return False


print("Output for Q2. : ")
print(mirror_string(sentence))
print(mirror_string(sentence1))
print("-------------------------------------------")

list_3 = ["a", "b", "c", "d", "a"]
list_4 = ["x", "x", "y", "y", "z", "x"]


def repetitive_elements_remover(mylist):
    elements = []
    for i in mylist:
        if i not in elements:
            elements.append(i)
    return elements


print("Output for Q3. : ")
print(repetitive_elements_remover(list_3))
print(repetitive_elements_remover(list_4))
print("-------------------------------------------")


def dict_of_number_of_repetition(mylist):
    my_dict = {}
    for i in set(mylist):  # by converting to set, there would be no redundancy of going throws same elements many times
        value = mylist.count(i)
        my_dict[i] = value

    return my_dict


print("Output for Q4. : ")
print(dict_of_number_of_repetition(list_3))
print(dict_of_number_of_repetition(list_4))
print("-------------------------------------------")

dict1 = {1: [5, 12, 9], 2: [8, 24, -5], 3: [10, 14, 190]}
dict2 = {"a": [12], "b": [99, 100, 101], "c": [-50, 0, 50]}


def new_dict(mydict):
    new_dict = {}
    for key, value in mydict.items():
        max_value = max(value)
        new_dict[key] = max_value
    return new_dict


print("Output for Q5. : ")
print(new_dict(dict1))
print(new_dict(dict2))
print("-------------------------------------------")

my_string = "my name is TARANOm I am 21"
my_string2 = "Hello, WORLD!   Python3 is Great... I have 2 hands & 1 nose."


def string_info(string):
    words_num = 1
    lowercase_num = 0
    uppercase_num = 0
    digits_num = 0
    words_num = len(string.split())
    for i in string:
        if i.islower():
            lowercase_num += 1
        if i.isupper():
            uppercase_num += 1
        if i.isdigit():
            digits_num += 1

    return tuple([words_num, uppercase_num, lowercase_num, digits_num])  # Note: tuple() is accepting only one argument


print("Output for Q6. : ")
print(string_info(my_string))
print(string_info(my_string2))
print("-------------------------------------------")


def new_string(string):
    words = string.split()
    capitalized_words = [w.capitalize() for w in words]
    string = "".join(capitalized_words)

    # string = string.replace(" ", "")  # Note: replace() doesnt change the string. it returns a copy
    return string


print("Output for Q7. : ")
print(new_string(my_string))
print(new_string(my_string2))
print("-------------------------------------------")
