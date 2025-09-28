
from flask import Flask,render_template,request,redirect,url_for,session,jsonify
from flask_sqlalchemy import *
import pymysql
from flask_mail import Mail
pymysql.install_as_MySQLdb()
import os
import random


root = str(os.getcwd()+"//static")

app_password="rgqh qxpd zrlx unkw"
app=Flask(__name__)
app.secret_key="vc28022004@k82tv588s7@gmail.com"
app.config["SQLALCHEMY_DATABASE_URI"]="mysql://ovinfote_ov:k82tv588s7123@localhost:3306/ovinfote_ovautomation"
app.config["SQLALCHEMY_TRACK_MODIFICATION"]=True
db=SQLAlchemy(app)
app.config['MAIL_SERVER']="smtp.gmail.com"
app.config['MAIL_PORT']=465
app.config['MAIL_USERNAME']="thorragnrok9@gmail.com"
app.config['MAIL_PASSWORD']=app_password
app.config['MAIL_USE_SSL']=True
app.config['MAIL_USE_TLS']=False
mail=Mail(app)


class users(db.Model):
    sno=db.Column(db.Integer,primary_key=True,autoincrement=True,nullable=False)
    verify=db.Column(db.Integer,nullable=False)
    name=db.Column(db.String(50),nullable=False)
    email=db.Column(db.String(80),nullable=False)
    password=db.Column(db.String(50),nullable=False)
    dob=db.Column(db.String(30),nullable=False)
    logo=db.Column(db.String(150))

class device(db.Model):
    email=db.Column(db.String(80),nullable=False)
    sno=db.Column(db.Integer,primary_key=True,autoincrement=True,nullable=False)
    devicename=db.Column(db.String(50),nullable=False)
    api=db.Column(db.String(400),nullable=False)
    logopath=db.Column(db.String(150),nullable=False)

class port(db.Model):
    email=db.Column(db.String(80),nullable=False)
    sno=db.Column(db.Integer,primary_key=True,autoincrement=True,nullable=False)
    devicename=db.Column(db.String(50),nullable=False)
    api=db.Column(db.String(400),nullable=False)
    portno=db.Column(db.Integer,nullable=False)
    portname=db.Column(db.String(150),nullable=False)
    porttype=db.Column(db.String(150),nullable=False)
    portvalue=db.Column(db.Integer,nullable=False)
    




#---------------------------FUNTION STARTS HERE-------------------------------
@app.route("/showdata/<string:email>/<string:password>/<string:devicename>/<string:api>")
def getdata(email,password,devicename,api):
    check=users.query.filter_by(email=email,password=password).first()
    data=[]
    devicename=devicename.lower()

    if check:
        print(api,devicename,email)
        d_device=device.query.filter_by(devicename=devicename,api=api,email=email).first()
        if d_device:
            port_status=port.query.filter_by(devicename=devicename,api=api,email=email).all()
            for pair in port_status:
                d={}
                d["portno"]=pair.portno
                d["portvalue"]=pair.portvalue
                data.append(d)
                # print(data)
        else:
            data=[f"Api or device Not Correct"]
    else:
        data=[f"Invalid Creditials"]   
    return jsonify(data)

@app.route("/")
def dashboard():
    return render_template("index.html")



# --------------------ACCOUNT MANAGMENT---------------------------
@app.route("/login",methods=["POST","GET"])
def login():
    if request.method=="POST":
        email=request.form.get("email")
        password=request.form.get("password")
        validation=users.query.filter_by(email=email,password=password).first()
        if validation:
            session["name"]=validation.name
            session["email"]=email
            session["logo"]=validation.logo
            return redirect(url_for("userdashboard"))
        elif email=="" or password=="":
            return render_template("login.html",msg="")

        else:
            return render_template("login.html",msg="invalid credentials")
    return render_template("login.html",msg="")

@app.route("/signup",methods=["GET","POST"])
def signup():
    if request.method=="POST":
        name=request.form.get("name")
        dob=request.form.get("dob")
        email=request.form.get("email")
        password=request.form.get("password")
        logo=request.files['logo']
        logopath=str(f"profile//{email}.jpeg")
        exist=users.query.filter_by(email=email).first()
        if exist:
            return render_template("signup.html",msg="Email already in use!")
        
        check=users.query.filter_by().all()
        if check:
            row=users(name=name,email=email,password=password,dob=dob,logo=logopath,verify=0)
            logo.save(os.path.join(root,logopath))
        else:
            row=users(sno=1,name=name,email=email,password=password,dob=dob,logo=logopath,verify=0)
            logo.save(os.path.join(root,logopath))
        db.session.add(row)
        db.session.commit()
        return redirect(url_for("login"))

    return render_template("signup.html",msg="")

@app.route("/verification",methods=["POST","GET"])
def verify():
    if "name" in session:
        check=users.query.filter_by(email=session['email']).first()

        if check.verify==0:

            if request.method=="POST":
                otp2=str(request.form.get("otp"))
                if otp2==str(session["otp"]):
                    check.verify=1
                    db.session.commit()
                    return render_template("verify.html",check=1,logo=session["logo"],name=session["name"])
                else:
                    print(session["otp"])
                    print(otp2)
                    return render_template("verify.html",msg="invalid OTP!",check=0,logo=session["logo"],name=session["name"])
            else:
                otp=random.randint(111111,999999)
                session["otp"]=otp
                mail.send_message("OVINFOTECH VERIFICATION CODE",
                                        sender="thorragnrok9@gmail.com",
                                        recipients=[session["email"]],
                                        body=f"Your 6-Digit OTP for Account Verification is {session['otp']}")
                return render_template("verify.html",check=0,logo=session["logo"],name=session["name"])
        else:
            return render_template("verify.html",check=1,logo=session["logo"],name=session["name"])
    else:
        return redirect(url_for("userdashboard"))
        

@app.route("/forget",methods=["POST","GET"])
def forget():
    if request.method=="POST":
        email=request.form.get("email")
        check=users.query.filter_by(email=email).first()
        mail.send_message("OVinfotech Password Forget",
                        sender="thorragnrok9@gmail.com",
                        recipients=[email],
                        body=f"Your password :- \t {check.password}")
        return redirect(url_for("login"))
    return render_template("forget.html")


@app.route("/signout")
def signout():
    if "name" in session:
        session.pop("name")
    return redirect(url_for("dashboard"))

@app.route("/profile",methods=["GET","POST"])
def profile():
    if "name" in session:
        if request.method=="POST":
            logo=request.files['logo']
            password=request.form.get("password")
            username=request.form.get("username")
            check=users.query.filter_by(email=session["email"]).first()
            logopath=str(f"profile//{session['email']}.jpeg")
            if check:
                logo.save(os.path.join(root,logopath))
                check.password=password
                check.name=username
                check.logo=logopath
                session["name"]=username
                session["logo"]=logopath
            db.session.commit()
            return redirect(url_for("userdashboard"))

        return render_template("profile.html",logo=session["logo"],name=session["name"])
    else:
        return redirect(url_for("userdashboard"))

# --------------------LOGIN---Signup----forget---END---------------------------

@app.route("/userdashboard")
def userdashboard():
    if "name" in session:
        Device=device.query.filter_by(email=session["email"]).all()
        active=port.query.filter_by(email=session["email"]).all()
        switchon=port.query.filter_by(email=session["email"],portvalue="0").all()
        total_device=len(Device)
        total_port=total_device*16
        total_active=len(active)
        total_on=len(switchon)

        return render_template("userdashboard.html",name=session["name"],logo=session["logo"],device=Device,total_active=total_active,total_device=total_device,total_port=total_port,total_on=total_on)
    else:
        return redirect(url_for("login"))

@app.route("/adddevice",methods=["POST","GET"])
def adddevice():
    if request.method=="POST":
        device_name=request.form.get("devicename")
        device_name=device_name.lower()
        r=True
        while r:
            api_key=str(random.randint(100000,9999999))
            found_api=device.query.filter_by(email=session["email"],api=api_key).first()
            if found_api:
                r=True
            else:
                r=False
        # api_key=request.form.get("apikey")
        logo=request.files["logo"]
        check=device.query.filter_by(email=session["email"],devicename=device_name).first()
        # temp=session["email"].index("@")
        # api_key+=session["email"][:temp]
        name=api_key+device_name
        logopath=str(f"device//{name}.jpeg")

        if check:
            return render_template("adddevice.html",logo=session["logo"],name=session["name"],msg="Device name should be unique")
        else:
            logo.save(os.path.join(root,logopath))
            check=device.query.filter_by().all()
            if len(check)>=1:
                entry=device(email=session["email"],devicename=device_name,api=api_key,logopath=logopath)
            else:
                entry=device(sno=1,email=session["email"],devicename=device_name,api=api_key,logopath=logopath)
            db.session.add(entry)
            db.session.commit()
            return redirect(url_for("userdashboard"))
    return render_template("adddevice.html",logo=session["logo"],name=session["name"])

@app.route("/configure")
def configure():
    if "name" in session:
        check=device.query.filter_by(email=session["email"]).all()
        return render_template("alldevice.html",logo=session["logo"],name=session["name"],device=check)
    else:
        return redirect(url_for("userdashboard"))  

# ---------------------------------UPDATE MECHANISM---------------------------------------- 
@app.route("/updatedevice")
def updatedevice():
    if "name" in session:
        check=device.query.filter_by(email=session["email"]).all()
        return render_template("updatedashboard.html",logo=session["logo"],name=session["name"],device=check)
    else:
        return redirect(url_for("userdashboard"))
@app.route("/update/<string:email>/<string:dname>/<string:api>",methods=["GET","POST"])    
def update(email,dname,api):
    if "name" in session:
        # print(f"api :- {api}\nemail:-{email}\ndeviceaname={dname}")
        if request.method=="POST":
            check=device.query.filter_by(email=session["email"],devicename=dname,api=api).first()
            if check:
                # print(check)
                temp=api+dname
                logopath=f"device//{temp}.jpeg"
                os.remove(os.path.join(root,logopath))
                device_name=request.form.get("device")
                device_name=device_name.lower()
                
                logo=request.files["logo"]
               
                name=api+device_name
                logopath=str(f"device//{name}.jpeg")
                
                check.devicename=device_name
                check.logopath=logopath
                logo.save(os.path.join(root,logopath))
                changeport=port.query.filter_by(email=email,devicename=dname,api=api).all()
                for i in changeport:
                    i.devicename=device_name
                db.session.commit()
                return redirect(url_for("userdashboard"))
            return redirect(url_for("updatedevice"))


        else:
            return render_template("updatedevice.html",logo=session["logo"],name=session["name"],email=email,devicename=dname,api=api)
    else:
        return redirect(url_for("userdashboard"))
# ---------------------------------UPDATE MECHANISM END-------------------------------------- 
# --------------------------delete funtion------------------------------
@app.route("/deletedevice")
def deletedevice():
    if "name" in session:
        check=device.query.filter_by(email=session["email"]).all()
        return render_template("deletedevice.html",logo=session["logo"],name=session["name"],device=check)
    else:
        return redirect(url_for("userdashboard"))

@app.route("/delete/<string:email>/<string:devicename>/<string:api>")
def delete(email,devicename,api):
    if "name" in session:
        # print(api)
        check=device.query.filter_by(email=email,api=api,devicename=devicename).first()
        checkport=port.query.filter_by(email=email,api=api,devicename=devicename).all()
        # print(check)
        if check:
            db.session.delete(check)
            for i in checkport:
                db.session.delete(i)
            temp=api+devicename
            logopath=f"device//{temp}.jpeg"
            os.remove(os.path.join(root,logopath))
        db.session.commit()

    return redirect(url_for("userdashboard"))

# ----------------------------end delete----------------------------------
@app.route("/addport/<string:email>/<string:dname>/<string:api>",methods=["POST","GET"])
def addport(email,dname,api):
    if "name" in session:
        total_use=port.query.filter_by(email=email,api=api,devicename=dname).all()
        left=16-len(total_use)

        if request.method=="POST":
            portname=request.form.get("portname")
            portno=request.form.get("portno")
            porttype=request.form.get("porttype")
            check=port.query.filter_by().all()
            exist_or_not=port.query.filter_by(email=email,api=api,devicename=dname,portno=portno).first()
            if exist_or_not:
                return render_template("addport.html",logo=session["logo"],name=session["name"],email=email,dname=dname,api=api,msg="Port already exist !",left=left)


            if check:
                entry=port(email=email,portname=portname,devicename=dname,api=api,portno=portno,porttype=porttype,portvalue=0)
            else:
                entry=port(sno=1,email=email,portname=portname,devicename=dname,api=api,portno=portno,porttype=porttype,portvalue=0)
            db.session.add(entry)
            db.session.commit()
            return redirect(f"/addport/{email}/{dname}/{api}")
        return render_template("addport.html",logo=session["logo"],name=session["name"],email=email,dname=dname,api=api,left=left)
    else:
        return redirect(url_for("userdashboard"))
    
@app.route("/portboard/<string:email>/<string:dname>/<string:api>")
def portboard(email,dname,api):
    if "name" in session:
        total_use=port.query.filter_by(email=email,devicename=dname,api=api).all()
        return render_template("portboard.html",logo=session["logo"],name=session["name"],ports=total_use,dname=dname)
    else:
        return redirect(url_for("userdashboard"))

@app.route("/toggle/<string:email>/<string:dname>/<string:api>/<string:portno>/<string:portvalue>")
def toggle(email,dname,api,portno,portvalue):
    if "name" in session:
        check=port.query.filter_by(email=email,api=api,portno=portno,devicename=dname).first()
        if check:
            if portvalue=="1" or portvalue=="0":
                check.portvalue=portvalue
                db.session.commit()
        return redirect(f"/portboard/{email}/{dname}/{api}")
    else:
        return redirect(url_for("userdashboard"))

# -------------------------------------STEP TO RUN-----------------------------------------
if __name__=="__main__":
    app.run(debug=True)