#Q2
def get_element(lst, index):
    try:
        return lst[index]
    except IndexError:
        return "Index out of range"

numbers = [10, 20, 30, 40]
print(get_element(numbers, 2))   
print(get_element(numbers, 10))  
