from datetime import datetime

def uuidGenerator(prefix="RQ"):
    if(prefix == "DR"):
        filename = "./data/donorDetails.txt"
    elif(prefix == "DN"):
        filename = "./data/donations.txt"
    elif(prefix == "RC"):
        filename = "./data/receiverDetails.txt"
    else:
        filename = "./data/requests.txt"
    with open(filename, 'r') as fp:
        last = fp.readlines()
        if(last):
            last = last[-1].split(",")[0][2:]
            return int(last)+1
        else:
            return 1

def cleanExpiredStock():
    c = []
    with open("./data/donations.txt", "r") as fp:
        for i in fp:
            l = i.strip().split(",")
            tm = datetime.strptime(l[4], "%Y-%m-%d %H:%M:%S").date()
            today = datetime.now().date()
            if((today - tm).days > 30):
                l[-1] = "E\n"
                i = ",".join(l)
            c.append(i)
    with open("./data/donations.txt", "w") as fp:
        for i in c:
            fp.write(i)
    print("Expired stock cleaned . . .")

def existance(who, *args):
    if(who == "DR"):
        filename = "./data/donorDetails.txt"
    else:
        filename = "./data/receiverDetails.txt"
    with open(filename, 'r') as fp:
        for line in fp:
            line = line.strip().split(",")
            if(line[1]==args[0] and line[2]==args[1] and line[3]==args[2] and line[4]==args[3] and line[5]==args[4] and line[6]==args[5]):
                return False
    return True


if __name__ == "__main__":
    print("This is helper file for app.py, it contains functions which are used in app.py and bloodBank.py")