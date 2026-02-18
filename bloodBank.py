from person import Donor, Receiver
from datetime import datetime
from helperMain import uuidGenerator, existance

class BloodBank:
    donors = []
    recievers = []
    def __init__(self, id, name, address, contactNo):
        self.id = id
        self.name = name
        self.address = address
        self.contactNo = contactNo
    
    def __str__(self):
        return f"{self.name},{self.address}"
        
    def addDonor(self, haveID, *args):
        if(haveID):
            try:
                id = args[0].upper()
                with open("data/donorDetails.txt", "r+") as fp:
                        while True:
                            start = fp.tell()
                            line = fp.readline()
                            if(not line):
                                break
                            l = line.split(",")
                            if(l[0] == id):
                                d = Donor(l[0],l[1],l[2],l[3],l[4],l[5],l[6],1)
                                BloodBank.donors.append(d)
                                l[-1] = str(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))+"\n"
                                fp.seek(start)
                                fp.write(",".join(l))
                                return True
            except Exception as e:
                print(e)
            return False
        else:
            id = "DR"+str(uuidGenerator("DR")).rjust(4,"0")
            try:
                name = args[0]
                age = args[1]
                gender = args[2]
                bGroup = args[3]
                contactNo = args[4]
                city = args[5]
                if(existance('DR',name,age,gender,contactNo,city,bGroup)):
                    d = Donor(id, name, age, gender, contactNo, city, bGroup)
                    BloodBank.donors.append(d)
                    return id
            except Exception as e:
                print(e)
                                    
    def searchDonor(self, args):
            id = args[0]
            with open("data/donorDetails.txt", "r") as fp:
                for row in fp:
                    l = row.split(",")
                    if(l[0]==id):
                        return row[:-1]
                else:
                    return ""
    
    def getRecordOfDonor(self, *args):
        id = self.searchDonor(args)
        if(id):
            id, name = id.split(",")[0:2]
            with open("data/donations.txt", "r") as fp:
                history = []
                for i in fp:
                    l = i.split(",")
                    if(l[1] == id):
                        history.append(tuple(i.strip().split(",")))
                return history
        else:
            return []
    
    def addReceiver(self,id, *args):
        if(id):
            try:
                rec_id = args[0].upper()
                quantity = args[1]
                with open("data/receiverDetails.txt", "r+") as fp:
                    while True:
                        start = fp.tell()
                        line = fp.readline().strip()
                        if(not line):
                            break
                        l = line.split(",")
                        if(l[0] == rec_id):
                            r = Receiver(l[0],l[1],l[2],l[3],l[4],l[5],l[6], quantity,1)
                            l[-1] = str(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))+"\n"
                            fp.seek(start)
                            fp.write(",".join(l))
                            return True
            except Exception as e:
                print(e)
            return False
        else:
            id = "RC"+str(uuidGenerator("RC")).rjust(4,"0")
            try:
                name = args[0]
                age = args[1]
                gender = args[2]
                bGroup = args[3]
                quantity = args[4]
                contactNo = args[5]
                city = args[6]
                if(existance('RC',name,age,gender,contactNo,city,bGroup)):
                    r = Receiver(id, name, age, gender, contactNo, city, bGroup, quantity)
                    BloodBank.recievers.append(r)
                    return id, r.status, r.stats
            except Exception as e:
                print(e)
    
    def searchReceiver(self, args):
        id = args[0]
        with open("data/receiverDetails.txt", "r") as fp:
            for row in fp:
                l = row.split(",")
                if(l[0]==id):
                    return row[:-1]
            else:
                return ""
            
    
    def getRecordOfReceiver(self, *args):
        id = self.searchReceiver(args)
        if(id):
            id, name = id.split(",")[0:2]
            with open("data/requests.txt", "r") as fp:
                history = []
                for i in fp:
                    l = i.strip().split(",")
                    if(l[1] == id):
                        history.append(tuple(l))
            return history
        else:
            return []