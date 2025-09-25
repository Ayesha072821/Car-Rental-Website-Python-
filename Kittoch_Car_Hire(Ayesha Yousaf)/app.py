import os
from flask import Flask, render_template, request, redirect, url_for,flash,session
from pymongo import MongoClient
from models.Customer import customer
from models.dbfile import database_connection
from models.Employee import employee
from models.Vehicle import vehicle
from models.Booking import booking
from datetime import datetime, date


app = Flask(__name__)

app.secret_key="secret"

#these are instances of all classes
#these instances will be used to perform all actions 
#these are globally defined to be get access by all functions
db=database_connection()
dbclient=db.connection_to_data_base()
new_cust=customer(dbclient)
new_veh=vehicle(dbclient)
new_emp=employee(dbclient)
new_booking=booking(dbclient)


#this is home route which will always take to mode selection when needed
@app.route("/")
def home():

    session["logged_in"]=False
    session["mode"]=None
    return render_template("mainpage.html")


#if mode is selected by user it will take to login page and login will perform action according to selected mode
# direcly login page is tried to open with no mode selected it will take to mode selection page
@app.route("/mode_selection",methods=["GET","POST"])
def mode_selection():
    
    if request.method=="POST":
        role=request.form["role"]
        if role:
            session["mode"]=role
            return render_template("login.html")

        
    
    return redirect(url_for("home"))
        

#this function checks whether the session is looged in or not
#if looged in then according to mode it is taken to relevant page
@app.route("/login_functionality")
def login_functionality():
    if not session.get("logged_in"):
        flash("Please log in first", "warning")
        return render_template("login.html")
    else:
        if session["mode"]=="admin":
            return render_template("admin_functionality.html")
        elif session["mode"]=="customer":
            return render_template("customer_page.html")
        else:
            return render_template("login.html")


    
#This function takes to customer functionality page
#this page is can be use by admin and customer 
@app.route("/customer_functionality")
def customer_functionality():
    if not session.get("logged_in"):
        flash("Please log in first", "warning")
        return render_template("login.html")
    
    if session.get("logged_in") and( session["mode"]=="admin" or session["mode"]=="customer"):
        return render_template("customer_functionality.html")
    


#This function takes to employee functionality page
@app.route("/employee_functionality")
def employee_functionality():
    if not session.get("logged_in"):
        flash("Please log in first", "warning")
        return render_template("login.html")
    
    if session.get("logged_in") and( session["mode"]=="admin" ):
        return render_template("employee_functionality.html")



#This function takes to vehicle functionality page
@app.route("/vehicle_functionality")
def vehicle_functionality():
    if not session.get("logged_in"):
        flash("Please log in first", "warning")
        return render_template("login.html")
    
    if session.get("logged_in") and( session["mode"]=="admin" ):
        return render_template("vehicle_functionality.html")


#This function takes to vehicle functionality page
@app.route("/booking_functionality")
def booking_functionality():
    if not session.get("logged_in"):
        flash("Please log in first", "warning")
        return render_template("login.html")
    
    if session["mode"]=="customer" or ( session["mode"]=="admin" ):
        return render_template("booking_functionality.html")
    

    
#This is login function. if admin is logging in hardcoded credentials are checks. if customer is logging in customer credentials are checked in customer dc
#through customer class
@app.route("/login",methods=["GET","POST"])
def login():
    if request.method=="POST":
        userid=request.form["username"]
        password=request.form["password"]

        if (session["mode"]=="admin"):

            if (userid=="ayesha" and password=="login123"):
                session["logged_in"]=True

                return render_template("admin_functionality.html")
        elif(session["mode"]=="customer"):
            if not new_cust.validate_customer(userid,password):
                flash("Invalid Credentials!","danger")
                return render_template("login.html")
            else:
                session["customer_id"]=userid
                session["fname"]=new_cust.get_fname()
                session["logged_in"]=True
                new_cust.set_id(userid)
                return render_template("customer_page.html")
        else:
                flash("Invalid username or password","danger")
                return render_template("login.html")


#This is function refers to page to add new customer
@app.route("/new_customer")
def new_customer():
    if session.get("logged_in") and session["mode"]=="admin":
        return render_template("new_customer.html")
    
    elif not session.get("logged_in") and session["mode"]=="customer":
        return render_template("new_customer.html")

    flash("You need to Login", "danger")
    return render_template("login.html")


#This is function refers to page to add new employee
@app.route("/new_employee")
def new_employee():
    if session.get("logged_in") and session["mode"]=="admin":
        return render_template("new_employee.html")
    
    flash("You need to Login", "danger")
    return render_template("login.html")

#This is function refers to page to add new vehicle
@app.route("/new_vehicle")
def new_vehicle():
    if session.get("logged_in") and session["mode"]=="admin":
        return render_template("new_vehicle.html")
    
    flash("You need to Login", "danger")
    return render_template("login.html")



#this takes us to delete customer page
@app.route("/delete_customer_page")
def delete_customer_page():
    if session.get("logged_in"):
        
        return render_template("delete_customer.html")
        
    flash("You need to login!","danger")
    return render_template("login.html")



#this takes usto delete employee page
@app.route("/delete_employee_page")
def delete_employee_page():
    if session.get("logged_in"):
        
        return render_template("delete_employee.html")
        
    flash("You need to login!","danger")
    return render_template("login.html")

@app.route("/delete_vehicle_page")
def delete_vehicle_page():
    if session.get("logged_in"):
        
        return render_template("delete_vehicle.html")
        
    flash("You need to login!","danger")
    return render_template("login.html")


@app.route("/edit_customer_page")
def edit_customer_page():
    if session.get("logged_in"):
        return render_template("edit_customer.html")
    
    flash("You need to login!","danger")
    return render_template("login.html")


@app.route("/edit_employee_page")
def edit_employee_page():
    if session.get("logged_in"):
        return render_template("edit_employee.html")
    
    flash("You need to login!","danger")
    return render_template("login.html")


@app.route("/edit_vehicle_page")
def edit_vehicle_page():
    if session.get("logged_in"):
        return render_template("edit_vehicle.html")
    
    flash("You need to login!","danger")
    return render_template("login.html")



#this function get all the field values and try to insert new customer in daatabase
@app.route("/add_customer",methods=["GET","POST"])
def add_customer():
    if not session.get("logged_in") and session["mode"]=="admin":
        flash("Please log in first", "warning")
        return redirect(url_for("home"))
    
    if request.method=="POST":
        cus_id=request.form['id']
        if not cus_id:
            flash("Please add customer id.","danger")
        else:
            
            exists=new_cust.findexistingid(cus_id)
            if  exists:
                flash("Customer with this License Number already exists!","danger")
                if session["mode"]=="admin":
                    return redirect(url_for("new_customer"))
                if session["mode"]=="customer":
                    return render_template("login.html")
            new_cust.set_id(cus_id)
            fname=request.form['firstname']
            lname=request.form['lastname']
            dob=request.form["dateofbirth"]
            gender=request.form["gender"]
            contact=request.form["contact"]
            password=request.form["password"]
            street=request.form["streetno"]
            town=request.form["town"]
            postcode=request.form["postcode"]
            if fname and lname and dob and gender and contact and password and street and postcode:
                new_cust.set_fname(fname)
                new_cust.set_lname(lname)
                new_cust.set_dob(dob)
                new_cust.set_gender(gender)
                new_cust.set_address(street,town,postcode)
                new_cust.set_contact(contact)
                new_cust.set_password(password)
                try:
                    new_cust.add_in_db()
                except Exception as e:
                    flash("Following error occured"+str(e),"danger")
                
                flash("Customer added Successfully!","success")
                new_cust.resetdetails()
                if session["mode"]=="admin":
                    return redirect(url_for("customer_functionality"))
                
                if session["mode"]=="customer":
                    return render_template("login.html")

#this function take all the field values fron new employee registration page and enter it in db
@app.route("/add_employee",methods=["GET","POST"])
def add_employee():
    if not session.get("logged_in") and session["mode"]=="admin":
        flash("Please log in first", "warning")
        return redirect(url_for("home"))
    
    if request.method=="POST":
        emp_id=request.form['id']
        if not emp_id:
            flash("Please add employee id.","danger")
        else:
            
            exists=new_emp.findexistingid(emp_id)
            if  exists:
                flash("Employee with this License Number already exists!","danger")
                return redirect(url_for("new_employee"))
                
            new_emp.set_id(emp_id)
            fname=request.form['firstname']
            lname=request.form['lastname']
            dob=request.form["dateofbirth"]
            gender=request.form["gender"]
            contact=request.form["contact"]
            password=request.form["password"]
            street=request.form["streetno"]
            town=request.form["town"]
            postcode=request.form["postcode"]
            if fname and lname and dob and gender and contact and password and street and postcode:
                new_emp.set_fname(fname)
                new_emp.set_lname(lname)
                new_emp.set_dob(dob)
                new_emp.set_gender(gender)
                new_emp.set_address(street,town,postcode)
                new_emp.set_contact(contact)
                new_emp.set_password(password)
                try:
                    new_emp.add_in_db()
                except Exception as e:
                    flash("Following error occured"+str(e),"danger")
                
                flash("Employee added Successfully!","success")
                new_emp.resetdetails()
                return redirect(url_for("employee_functionality"))
                
#this function take all the field values fron new employee registration page and enter it in db
@app.route("/add_vehicle",methods=["GET","POST"])
def add_vehicle():
    if not session.get("logged_in") and session["mode"]=="admin":
        flash("Please log in first", "warning")
        return redirect(url_for("home"))
    
    if request.method=="POST":
        vehicle_id=request.form['id']
        if not vehicle_id:
            flash("Please add Vehicle id.","danger")
        else:
            
            exists=new_veh.findexistingid(vehicle_id)
            if  exists:
                flash("Vehicle with this registration number already exists!","danger")
                return redirect(url_for("new_vehicle"))
                
            new_veh.set_id(vehicle_id)
            make=request.form['make']
            model=request.form['model']
            category=request.form["category"]
            passenger=request.form["passenger"]
            capacity=request.form["capacity"]
            fuel=request.form["fuel"]
            dateofpurchase=request.form["dateofpurchase"]
            availability=request.form["availability"]
            costperday=request.form["costperday"]
            vehicle_image=request.form["vehicle_image"]
            
            image_path = os.path.join("static", "images", "vehicles", vehicle_image)

            if not os.path.exists(image_path):
                flash(f"No such image file exists: {vehicle_image}", "danger")
                return redirect(url_for("new_vehicle"))
            if make and model and category and passenger and capacity and fuel and dateofpurchase and availability and costperday:
                new_veh.set_make(make)
                new_veh.set_model(model)
                new_veh.set_category(category)
                new_veh.set_passengers(passenger)
                new_veh.set_capacity(capacity)
                new_veh.set_fuel(fuel)
                new_veh.set_dateofpurchase(dateofpurchase)
                new_veh.set_availability(availability)
                new_veh.set_costperday(costperday)
                new_veh.set_vehicle_image(vehicle_image)
                try:
                    new_veh.add_in_db()
                except Exception as e:
                    flash("Following error occured"+str(e),"danger")
                
                flash("Vehicle added Successfully!","success")
                new_veh.resetdetails()
                return redirect(url_for("vehicle_functionality"))




#this function here delete the customer
@app.route("/delete_customer",methods=["GET","POST"])
def delete_customer():
    if session.get("logged_in" ):
        if request.method=="POST":
            id=request.form["id"]
            if session["mode"]=="admin":
                if(not new_cust.findexistingid(id)):
                    flash("No Such Customer Exists!","danger")
                    return redirect(url_for("delete_customer_page"))
                
                new_cust.set_id(id)
                try:
                    new_cust.delete_from_db()
                    flash("Customer with ID: "+id +"  successfully deleted","success")
                    new_cust.resetdetails()
                

                except Exception as e:
                    flash("Following error occured "+ str(e),"danger")
              
                return redirect(url_for("customer_functionality"))
            
            if session["mode"]=="customer" and id==session["customer_id"]:
                
                try:
                    new_cust.delete_from_db()
                    print(new_cust.get_id())
                    flash("Customer with ID: "+id +"successfully deleted","success")
                    new_cust.resetdetails()
                

                except Exception as e:
                    flash("Following error occured "+ str(e),"danger")

                return redirect(url_for("home"))
            else:
                flash("Your ID do not match with id entered.Please enter your own id!","danger")
                return render_template("delete_customer.html")
            
    flash("You are not logged in!","danger")
    return render_template("login.html")





#this function here delete the employee
@app.route("/delete_employee",methods=["GET","POST"])
def delete_employee():
    if session.get("logged_in" ):
        if request.method=="POST":
            id=request.form["id"]
            if session["mode"]=="admin":
                if(not new_emp.findexistingid(id)):
                    flash("No Such Employee Exists!","danger")
                    return redirect(url_for("delete_employee_page"))
                
                new_emp.set_id(id)
                try:
                    new_emp.delete_from_db()
                    flash("Employee with ID: "+id +"  successfully deleted","success")
                    new_emp.resetdetails()
                

                except Exception as e:
                    flash("Following error occured "+ str(e),"danger")
              
                return redirect(url_for("employee_functionality"))
    flash("You are not logged in!","danger")
    return render_template("login.html")
            

#this function here delete the employee
@app.route("/delete_vehicle",methods=["GET","POST"])
def delete_vehicle():
    if session.get("logged_in" ):
        if request.method=="POST":
            id=request.form["id"]
            if session["mode"]=="admin":
                if(not new_veh.findexistingid(id)):
                    flash("No Such Vehicle Exists!","danger")
                    return redirect(url_for("delete_employee_page"))
                
                new_veh.set_id(id)
                try:
                    new_veh.delete_from_db()
                    flash("Vehicle with ID: "+id +"  successfully deleted","success")
                    new_veh.resetdetails()
                

                except Exception as e:
                    flash("Following error occured "+ str(e),"danger")
              
                return redirect(url_for("vehicle_functionality"))
    flash("You are not logged in!","danger")
    return render_template("login.html")
            
            



#this functions gets data againt customer id and send it to update details page
@app.route("/edit_customer",methods=["GET","POST"])
def edit_customer():
    if session.get("logged_in"):
        if request.method=="POST":
            userid=request.form["id"]
            if not new_cust.findexistingid(userid):
                flash("No such Id exists!","danger")
                return redirect(url_for("edit_customer_page"))
            new_cust.set_id(userid)
            new_cust.get_list_from_db()
            customer_list=new_cust.get_dict()
            
            return render_template("update_customer_details.html",cust_list=customer_list)

@app.route("/update_customer",methods=["GET","POST"])
def update_customer():
    if session.get("logged_in"):
        if request.method=="POST":
            
            fname=request.form['firstname']
            lname=request.form['lastname']
            dob=request.form["dateofbirth"]
            gender=request.form["gender"]
            contact=request.form["contact"]
            password=request.form["password"]
            street=request.form["streetno"]
            town=request.form["town"]
            postcode=request.form["postcode"]
            if fname and lname and dob and gender and contact and password and street and postcode:
                new_cust.set_fname(fname)
                new_cust.set_lname(lname)
                new_cust.set_dob(dob)
                new_cust.set_gender(gender)
                new_cust.set_address(street,town,postcode)
                new_cust.set_contact(contact)
                new_cust.set_password(password)
                try:
                    new_cust.update_in_db()
                    flash("Customer Details updated successfully","success")
                    if session["mode"]=="admin":
                        new_cust.resetdetails()
                    return render_template("customer_functionality.html")
                except Exception as e:
                    flash(" Following error occured: "+str(e),"danger")
                    return render_template("customer_functionality.html")
    else:
        flash("You need to login!","danger")
        return redirect(url_for("home"))


#this functions gets data againt employee id and send it to update details page
@app.route("/edit_employee",methods=["GET","POST"])
def edit_employee():
    if session.get("logged_in"):
        if request.method=="POST":
            userid=request.form["id"]
            if not new_emp.findexistingid(userid):
                flash("No such Id exists!","danger")
                return redirect(url_for("edit_employee_page"))
            new_emp.set_id(userid)
            new_emp.get_list_from_db()
            employee_list=new_emp.get_dict()
            
            return render_template("update_employee_details.html",emp_list=employee_list)

@app.route("/update_employee",methods=["GET","POST"])
def update_employee():
    if session.get("logged_in"):
        if request.method=="POST":
            
            fname=request.form['firstname']
            lname=request.form['lastname']
            dob=request.form["dateofbirth"]
            gender=request.form["gender"]
            contact=request.form["contact"]
            password=request.form["password"]
            street=request.form["streetno"]
            town=request.form["town"]
            postcode=request.form["postcode"]
            if fname and lname and dob and gender and contact and password and street and postcode:
                new_emp.set_fname(fname)
                new_emp.set_lname(lname)
                new_emp.set_dob(dob)
                new_emp.set_gender(gender)
                new_emp.set_address(street,town,postcode)
                new_emp.set_contact(contact)
                new_emp.set_password(password)
                try:
                    new_emp.update_in_db()
                    flash("Employee Details updated successfully","success")
                    
                    new_emp.resetdetails()
                    return render_template("employee_functionality.html")
                except Exception as e:
                    flash(" Following error occured: "+str(e),"danger")
                    return render_template("employee_functionality.html")
    else:
        flash("You need to login!","danger")
        return redirect(url_for("home"))
    

#this functions gets data againt employee id and send it to update details page
@app.route("/edit_vehicle",methods=["GET","POST"])
def edit_vehicle():
    if session.get("logged_in"):
        if request.method=="POST":
            vehid=request.form["id"]
            if not new_veh.findexistingid(vehid):
                flash("No such Id exists!","danger")
                return redirect(url_for("edit_vehicle_page"))
            new_veh.set_id(vehid)
            new_veh.get_list_from_db()
            vehicle_list=new_veh.get_dict()
            
            return render_template("update_vehicle_details.html",veh_list=vehicle_list)
            

@app.route("/update_vehicle",methods=["GET","POST"])
def update_vehicle():
    if session.get("logged_in"):
        if request.method=="POST":
            
            
            make=request.form['make']
            model=request.form['model']
            category=request.form["category"]
            passenger=request.form["passenger"]
            capacity=request.form["capacity"]
            fuel=request.form["fuel"]
            dateofpurchase=request.form["dateofpurchase"]
            availability=request.form["availability"]
            costperday=request.form["costperday"]
            vehicle_image=request.form["vehicle_image"]
            
            image_path = os.path.join("static", "images", "vehicles", vehicle_image)

            if not os.path.exists(image_path):
                flash(f"No such image file exists: {vehicle_image}", "danger")
                vehicle_list=new_veh.get_dict()
            
                return render_template("update_vehicle_details.html",veh_list=vehicle_list)
            if make and model and category and passenger and capacity and fuel and dateofpurchase and availability and costperday:
                new_veh.set_make(make)
                new_veh.set_model(model)
                new_veh.set_category(category)
                new_veh.set_passengers(passenger)
                new_veh.set_capacity(capacity)
                new_veh.set_fuel(fuel)
                new_veh.set_dateofpurchase(dateofpurchase)
                new_veh.set_availability(availability)
                new_veh.set_costperday(costperday)
                new_veh.set_vehicle_image(vehicle_image)
                try:
                    new_veh.update_in_db()
                    flash("Vehicle Details updated successfully","success")
                    
                    new_veh.resetdetails()
                    
                except Exception as e:
                    flash(" Following error occured: "+str(e),"danger")
                return render_template("vehicle_functionality.html")
    else:
        flash("You need to login!","danger")
        return redirect(url_for("home"))


@app.route("/view_vehicles")
def view_vehicles():
    if session["logged_in"]==True:
        if session["mode"]=="admin" or session["mode"]=="customer":
            vehicles_list=new_veh.get_all_vehicles()
            if not vehicles_list:
                flash("No vehicles to display!","danger")
            return render_template("booking_page.html",vehicles=vehicles_list)      

@app.route("/vehicle_details/<veh_id>")
def vehicle_details(veh_id):
    if not session.get("logged_in"):
        flash("Please log in first", "warning")
        return redirect(url_for("home"))

    new_veh.set_id(veh_id)
    new_veh.get_list_from_db()
    vehicle_det=new_veh.get_dict()

    if not vehicle_det:
        flash("Vehicle not found!", "danger")
        return redirect(url_for("booking_page"))

    return render_template("vehicle_details.html", vehicle=vehicle_det)


@app.route("/booking_details/<veh_id>",methods=["GET", "POST"])
def booking_details(veh_id):
    if session.get("logged_in"):
        # Fetch vehicle from DB
        new_veh.set_id(veh_id)
        new_veh.get_list_from_db()
        vehicle_det = new_veh.get_dict()

        if not vehicle_det:
            flash("Vehicle not found!", "danger")
            return redirect(url_for("vehicle_functionality"))
        new_veh.resetdetails()
        return render_template("booking_information.html", vehicle=vehicle_det)

    flash("Please log in first", "warning")
    return redirect(url_for("home"))


@app.route("/add_booking/<veh_id>",methods=["GET","POST"])
def add_booking(veh_id):
    if(session["logged_in"]==True):
        if(session["mode"]=="admin"):
            cust_id=request.form["customer_id"]
            
            exists=new_cust.findexistingid(cust_id)
            if not exists:
                flash("No customer exists with ID: "+ cust_id,"error")
                new_cust.resetdetails()
                return redirect(url_for("vehicle_details",veh_id=veh_id))
        today = datetime.combine(date.today(), datetime.min.time())
        new_booking.set_booking_date(today)
        if session["mode"]=="customer":
            cust_id=session["customer_id"]
            
        start_date=request.form["start_date"]
        start_time=request.form["start_time"]
        end_date=request.form["end_date"]
        end_time=request.form["end_time"]
        pickup=request.form["pickup_town"]
        dropoff=request.form["dropoff_town"]
        cost=request.form["total_cost"]
        new_booking.set_customer_id(cust_id)
        new_booking.set_vehicle_id(veh_id)
        new_booking.set_booking_date(today)
        new_booking.set_start_date(start_date)
        new_booking.set_start_time(start_time)
        new_booking.set_return_date(end_date)
        new_booking.set_return_time(end_time)
        new_booking.set_pickup_location(pickup)
        new_booking.set_dropoff_location(dropoff)
        new_booking.set_total_cost(cost)
        try:
            new_booking.add_in_db()
            flash("Booking created successfully!","success")
            return redirect(url_for("login_functionality"))
        except Exception as e:
            flash("Booking Unsuccessful! Following error occured: "+str(e),"danger")
            return redirect(url_for("login_functionality"))



@app.route("/delete_booking_functionality")
def delete_booking_functionality():
    if not session.get("logged_in"):
        flash("Please log in first", "warning")
        return redirect(url_for("home"))
    if session["mode"]=="admin":
        bookings = list(new_booking.get_all_bookings())  
    if session["mode"]=="customer":
        bookings = list(new_booking.get_all_customer_bookings(session["customer_id"])) 

    return render_template("delete_bookings.html", bookings=bookings)  
      

@app.route("/delete_booking/<booking_id>", methods=["POST"])
def delete_booking(booking_id):
    if not session.get("logged_in"):
        flash("Please log in first", "warning")
        return redirect(url_for("home"))

    try:
        new_booking.delete_from_db(booking_id)
        flash(f"Booking {booking_id} deleted successfully!", "success")
    except Exception as e:
        flash(f"Error deleting booking: {e}", "danger")

    return redirect(url_for("booking_functionality"))

#when user clickks edit booking.
#if user is admin all booking are shown.
#if user is customer all customer booking are shown
@app.route("/edit_booking_functionality")
def edit_booking_functionality():
    if not session.get("logged_in"):
        flash("Please log in first", "warning")
        return redirect(url_for("home"))
    if session["mode"]=="admin":
        bookings = list(new_booking.get_all_bookings())  
    if session["mode"]=="customer":
        bookings = list(new_booking.get_all_customer_bookings(session["customer_id"])) 

    return render_template("edit_bookings.html", bookings=bookings) 

@app.route("/get_booking_details/<booking_id>/<vehicle_id>",methods=["GET","POST"])
def get_booking_details(booking_id,vehicle_id):
    if session["logged_in"]==False:
        flash("You need to login!","danger")
        return render_template("login.html")
    booking = new_booking.get_booking_details(booking_id)
    new_veh.set_id(vehicle_id)
    new_veh.get_list_from_db()
    veh_list=new_veh.get_dict()
    if not booking:
        flash("Booking not found!", "danger")
        return redirect(url_for("booking_functionality"))
    
    return render_template("update_booking_details.html", booking=booking,vehicle=veh_list)



#this function take booking id and and get all the updated information and tr to update the booking information.
@app.route("/update_booking_details/<booking_id>",methods=["GET","POST"])
def update_booking_details(booking_id):
    if session.get("logged_in"):
        if request.method=="POST":
            start_date=request.form["start_date"]
            start_time=request.form["start_time"]
            end_date=request.form["end_date"]
            end_time=request.form["end_time"]
            pickup=request.form["pickup_town"]
            dropoff=request.form["dropoff_town"]
            cost=request.form["total_cost"]
            data={"start_date":start_date,"start_time":start_time,"return_date":end_date,"return_time":end_time,"pickup_location":pickup,"dropoff_location":dropoff,"total_cost":cost}
            new_booking.set_bookingid(booking_id)
            try:
                new_booking.update_booking(data)
                flash("Booking updated successfully!","success")
                new_booking.resetdetails()
                return render_template("booking_functionality.html")

            except Exception as e:
                flash("Following error occured. "+str(e),"danger")
                new_booking.resetdetails()
                return render_template("booking_functionality.html")
            
            
    else:
        flash("You need to log in!","danger")
        return redirect(url_for("home"))

    



#this is for logout
## all session variables are popped out and person is taken to hame page
@app.route("/logout")
def logout():
    session.pop("logged_in",None)
    session.pop("mode",None)
    session.pop("customer_id",None)
    session.pop("fname",None)
    flash("You have been logged out","info")
    new_cust.resetdetails()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
