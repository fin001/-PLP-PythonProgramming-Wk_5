class MobilePhone:
    def __init__(self, brand, model,):
        self.brand = brand    
        self.model = model    
	   

    def call(self):
        print(f"The {self.brand} is making a call")
    

phone_1 = MobilePhone("Samsung", "Galaxy S22")
phone_2 = MobilePhone("I phone", "15 Pro Max")
phone_3 = MobilePhone("Nokia", "3210")




print(phone_1.brand, phone_1.model)
print(phone_2.brand, phone_2.model)
print(phone_3.brand, phone_3.model)  

phone_1.call()
phone_2.call()
phone_3.call()
