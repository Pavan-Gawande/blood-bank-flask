from flask import Flask, render_template, request, redirect, session
from bloodBank import BloodBank
from helperMain import cleanExpiredStock

app = Flask(__name__)
app.secret_key = "your_secret_key_here"

bb = BloodBank(101, "G1 Blood Bank", "Pune", "9876543210")
cleanExpiredStock()

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        role = request.form["role"]
        username = request.form["username"]
        password = request.form["password"]

        if role == "donor" and username == "donor" and password == "donor@123":
            session["role"] = "donor"
            return redirect("/donor")

        if role == "receiver" and username == "receiver" and password == "receiver@123":
            session["role"] = "receiver"
            return redirect("/receiver")

        return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")

# Admin dashboard
@app.route("/admin",  methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        role = request.form["role"]
        username = request.form["username"]
        password = request.form["password"]

        if role == "admin" and username == "admin" and password == "admin@123":
            session["role"] = "admin"
            return redirect("/admin/dashboard")

        return render_template("login.html", error="Invalid credentials")
        
    return render_template("login.html")

@app.route("/admin/dashboard")
def admin_dashboard():
    return render_template("admin/dashboard.html")

@app.route("/admin/stock")
def admin_stock():
    with open("./data/donations.txt", "r") as fp:
        stock = {
            "A+":0,"A-":0, "B+":0, "B-":0,
            "AB+":0, "AB-":0, "O+":0, "O-":0
        }
        for i in fp:
            l = i.strip().split(",")
            if(l[-1] == "A"):
                stock[l[3]] += 1

    return render_template("admin/stock.html", stock=stock)

@app.route("/admin/donors" , methods=["GET", "POST"])
def admin_donors():
    if request.method == "POST":
        donor_id = request.form["donor_id"].upper()
        donor_history =  bb.getRecordOfDonor(donor_id)
        return render_template("admin/donors.html", donor_id=donor_id, history=donor_history)

    return render_template("admin/donors.html")

@app.route("/admin/receivers", methods=["GET", "POST"])
def admin_receivers():
    if request.method == "POST":
        rec_id = request.form["rec_id"].upper()
        rec_history = bb.getRecordOfReceiver(rec_id)
        return render_template("admin/receivers.html", rec_id=rec_id, history=rec_history)

    return render_template("admin/receivers.html")

@app.route("/admin/requests")
def admin_requests():
    requests = []
    with open("./data/requests.txt", "r") as fp:
        for i in fp:
            requests.append(i.strip().split(","))
                    
    return render_template("admin/requests.html", requests=requests)


# Donor dashboard
@app.route("/donor")
def donor_dashboard():
    if session.get("role") != "donor":
        return redirect("/")
    
    return render_template("donor/dashboard.html")

@app.route("/donor/donate", methods=["GET", "POST"])
def donor_donate():
    if session.get("role") != "donor":
        return redirect("/")
    
    elif request.method == "POST":
        try:
            donor_id = request.form.get("donor_id", "").upper()
            if donor_id:
                found = bb.addDonor(1, donor_id)
                if not found:
                    return render_template("donor/donate.html", error="Invalid Donor ID")
                return render_template("donor/donate.html", donor_id=donor_id)
            else:
                name = request.form.get("name", "").strip().upper()
                age = request.form.get("age", "").strip()
                gender = request.form.get("gender").strip().upper()
                blood_group = request.form.get("blood").strip().upper()
                phone = request.form.get("phone").strip()
                city = request.form.get("city", "").strip().upper()
                donor_id = bb.addDonor(0, name, age, gender, blood_group, phone, city)
                return render_template("donor/donate.html", donor_id = donor_id)
        except Exception as e:
            return render_template("donor/donate.html", error=str(e))
        
    return render_template("donor/donate.html")

@app.route("/donor/history", methods=["GET", "POST"])
def donor_history():
    if session.get("role") != "donor":
        return redirect("/")
    
    elif request.method == "POST":
        donor_id = request.form["donor_id"].upper()
        donor_history = bb.getRecordOfDonor(donor_id)
        return render_template("donor/history.html", donor_id=donor_id, history=donor_history)

    return render_template("donor/history.html")



#receiver dashboard
@app.route("/receiver")
def receiver_dashboard():
    if session.get("role") != "receiver":
        return redirect("/")
    return render_template("receiver/dashboard.html")

@app.route("/receiver/request", methods=["GET", "POST"])
def receiver_request():
    if session.get("role") != "receiver":
        return redirect("/")
    
    elif request.method == "POST":
        try:
            rec_id = request.form.get("rec_id", "").upper()
            units = request.form.get("units", "").strip()
            if rec_id:
                found = bb.addReceiver(1, rec_id, units)
                if not found:
                    return render_template("receiver/request.html", error="Invalid Receiver ID")
                return render_template("receiver/request.html", rec_id=rec_id)
            else:
                name = request.form.get("name", "").strip().upper()
                age = request.form.get("age", "").strip()
                gender = request.form.get("gender").strip().upper()
                blood_group = request.form.get("blood").strip().upper()
                quantity = request.form.get("units").strip()
                phone = request.form.get("phone").strip()
                city = request.form.get("city", "").strip().upper()
                rec_id, status, stats = bb.addReceiver(0, name, age, gender, blood_group, quantity, phone, city)
                if(status != "approved"):
                    donors = []
                    with open("./data/donorDetails.txt", "r") as fp:
                        for i in fp:
                            l = i.strip().split(",")
                            if(l[6] == blood_group):
                                donors.append(l[1:])
                    return render_template("receiver/request.html", rec_id = rec_id, status=status, stats=stats, donors=donors)
                return render_template("receiver/request.html", rec_id = rec_id, status=status, stats=stats)
        except Exception as e:
            return render_template("receiver/request.html", error=str(e))

    return render_template("receiver/request.html")

@app.route("/receiver/history", methods=["GET", "POST"])
def receiver_history():
    if session.get("role") != "receiver":
        return redirect("/")

    if request.method == "POST":
        rec_id = request.form["rec_id"].upper()
        rec_history = bb.getRecordOfReceiver(rec_id)
        return render_template("receiver/history.html", rec_id=rec_id, history=rec_history)

    return render_template("receiver/history.html")




if __name__ == "__main__":
    app.run(debug=True)