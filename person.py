from abc import ABC, abstractmethod
from datetime import datetime
from helperMain import uuidGenerator

class Person(ABC):
    def __init__(self, id, name, age, gender, contact, city):
        self.id = id
        self.name = name
        self.age = age
        self.gender = gender
        self.contact = contact
        self.city = city
    
    @abstractmethod
    def saveData(self):
        pass

class Donor(Person):
    def __init__(self, id, name, age, gender, contact, city, donatedBGroup, *flag):
        super().__init__(id, name, age, gender, contact, city)
        self.donatedBGroup = donatedBGroup
        self.saveData(flag)

    def saveData(self, flag=0):
        if(not flag):
            with open("./data/donorDetails.txt", "a") as fp:
                fp.write(f"{self.id},{self.name},{self.age},{self.gender},{self.contact},{self.city},{self.donatedBGroup},{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        with open("./data/donations.txt", "a") as fp:
                id = "DN"+str(uuidGenerator("DN")).rjust(4,"0")
                fp.write(f"{id},{self.id},{self.name},{self.donatedBGroup},{datetime.now().strftime('%Y-%m-%d %H:%M:%S')},A\n")


class Receiver(Person):
    def __init__(self, id, name, age, gender, contact, city, requiredBGroup, quantity, *flag):
        super().__init__(id, name, age, gender, contact, city)
        self.requiredBGroup = requiredBGroup
        self.status = "pending"
        self.quantity = int(quantity)
        self.stats = (0, self.quantity)
        self.checkAvailable()
        self.saveData(flag)
    
    def checkAvailable(self):
        fulfilled = False
        container = []
        cnt = 0
        with open("./data/donations.txt", "r") as fp:
            for row in fp:
                parts = row.strip().split(",")
                if(parts[3]==self.requiredBGroup and parts[5]=='A' and not fulfilled):
                    parts[5] = 'D'
                    cnt += 1
                    container.append(",".join(parts)+"\n")
                    if(cnt == self.quantity):
                        fulfilled = True
                else:
                    container.append(row)
        with open("./data/donations.txt", "w") as fp:
            for i in container:
                fp.write(i)
        if(cnt == 0):
            self.status = "rejected"
            self.stats = (0, self.quantity)
        elif(cnt < self.quantity):
            self.status = "partial"
            self.stats = (cnt, self.quantity)
        else:
            self.status = "approved"
            self.stats = (self.quantity, self.quantity)
        self.fulfilled = cnt
        
    
    def saveData(self, flag=0):
        if(not flag):
            with open("./data/receiverDetails.txt", "a") as fp:
                fp.write(f"{self.id},{self.name},{self.age},{self.gender},{self.contact},{self.city},{self.requiredBGroup}\n")
        with open("./data/requests.txt", "a") as fp:
            rqID = "RQ"+str(uuidGenerator("RQ")).rjust(4,"0")
            fp.write(f"{rqID},{self.id},{self.name},{self.requiredBGroup},{self.quantity},{datetime.now().strftime('%Y-%m-%d %H:%M:%S')},{self.fulfilled},{self.status}\n")