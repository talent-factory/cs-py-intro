first_name = 'Peter'

list_of_persons = [
    {
        'first_name': first_name,
        'last_name': 'Peters',
        'email': 'john.peter@hotmail.com',
        'phone': '0123456789',
        'address': {
            'street': 'Thiunstrasse',
            'city': 'London',
            'zipcode': '12345'
        }
    },
    {
        'first_name': first_name,
        'last_name': 'Peters',
        'email': 'john.peter@hotmail.com',
        'phone': '0123456789',
        'address': {
            'street': 'Bernstrasse',
            'city': 'London',
            'zipcode': '12345'
        }
    }
]

print(list_of_persons[1]['address']['street'])
