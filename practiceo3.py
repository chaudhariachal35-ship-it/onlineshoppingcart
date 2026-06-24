#Q3
def get_value(data, key):
    try:
        print(data[key])
    except KeyError:
        print("this key is not found!!")

dict= {"name": "Samruddhi","age": 20}

print(get_value(dict, "city"))