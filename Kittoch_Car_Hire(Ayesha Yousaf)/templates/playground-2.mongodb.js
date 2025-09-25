use("Kittoch_Car_Hire");
db.createCollection("customers", {
    validator: {
        $jsonSchema: {
            bsonType: "object",
            required: ["customer_id", "password", "fname", "lname","dob","street","town","post_code","contact"],
            properties: {
              customer_id:{bsonType:"string"},
              password:{bsonType:"string"},
              gender:{enum:["Female","Male","Prefer Not To Say"]},
              fname:{bsonType:"string"},
              lname:{bsonType:"string"},
              dob:{bsonType:"date"},
              street:{bsonType:"string"},
              town:{enum:["Glasgow","Prestwick Airport"]},
              post_code:{bsonType:"string"},
              contact:{bsonType:"string"}
              
               }
                }
        }
    });

db.createCollection("employees", {
    validator: {
        $jsonSchema: {
            bsonType: "object",
            required: ["employee_id", "password", "fname", "lname","dob","street","town","post_code","contact"],
            properties: {
              customer_id:{bsonType:"string"},
              password:{bsonType:"string"},
              gender:{enum:["Female","Male","Prefer Not To Say"]},
              fname:{bsonType:"string"},
              lname:{bsonType:"string"},
              dob:{bsonType:"date"},
              street:{bsonType:"string"},
              town:{enum:["Glasgow","Prestwick Airport"]},
              post_code:{bsonType:"string"},
              contact:{bsonType:"string"}
              
               }
                }
        }
    });

db.createCollection("vehicles", {
    validator: {
        $jsonSchema: {
            bsonType: "object",
            required: ["vehicle_id", "make", "model", "category","passengers","capacity","fuel","date_of_purchase","cost_per_day"],
            properties: {
              vehicle_id:{bsonType:"string"},
              make:{bsonType:"int"},
              model:{enum:["Honda","Skoda","BMW","KIA","Golf"]},
              category:{enum:["CAT_A","CAT_B","CAT_S","CAT_N"]},
              passengers:{bsonType:"string"},
              capacity:{enum:["1000-2000(L)","2000-4000(L)"]},
              fuel:{enum:["Petrol","Diesel","Hybrid"]},
              date_of_purchase:{bsonType:"date"},
              availability:{enum:["Available","Not_Available"]},
              cost_per_day:{bsonType:"int"},
              vehicle_image:{bsonType:"string"}
               }
                }
        }
    });
db.createCollection("booking", {
    validator: {
        $jsonSchema: {
            bsonType: "object",
            required: ["booking_id","customer_id","vehicle_id", "booking_date", "start_date", "start_time","return_date","return_time","pickup_location","dropoff_location"],
            properties: {
              booking_id_id:{bsonType:"string"},
              customer_id:{bsonType:"string"},
              vehicle_id:{bsonType:"string"},
              booking_date:{bsonType:"date"},
              start_date:{bsonType:"date"},
              start_time:{bsonType:"time"},
              return_date:{bsonType:"date"},
              return_time:{bsonType:"time"},
              pickup_location:{bsonType:"string"},
              dropoff_location:{bsonType:"string"},
              total_cost:{bsonType:"string"}
               }
                }
        }
    });
    db.employees.createIndex({employee_id:1},{unique:true});


    db.customers.createIndex({customer_id:1},{unique:true});
    db.vehicles.createIndex({vehicle_id:1},{unique:true})
    db.booking.createIndex({vehicle_id:1},{unique:true})
