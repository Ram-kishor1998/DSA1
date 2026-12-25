def flat_dict(data):
    new_dict = {}

    for key, value in data.items():
        if isinstance(value, dict):
            new_dict.update(flat_dict(value))
        else:
            new_dict[key] = value

    return new_dict        

data = {
    "name":"ram",
    "vill":"jatoli",
    "data1":{
        "city":"delhi"
    }
}

result = flat_dict(data)
print(result)

