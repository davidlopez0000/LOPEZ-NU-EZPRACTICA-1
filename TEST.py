from faker import Faker 

tilin = Faker() 

for _ in range(10): 
    print(tilin.name())

    for _ in range(1):
        print(tilin.phone_number())