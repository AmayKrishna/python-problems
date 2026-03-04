expenses = [
("Shyam", 1200),
("Arjun", 1500),
("Shyam", 800),
("Meera", 1000)
]
def calculate_total_expense(expenses):
    total = 0
    for name,amount in expenses:
        total=total + amount
    print(total)
    
def calculate_individual_expense(expenses):
    result={}
    for name,amount in expenses:
        if name in result:
           result[name] += amount
        else:
            result[name]= amount
    print(result)