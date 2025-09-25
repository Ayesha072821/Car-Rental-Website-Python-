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

    db.customers.createIndex({customer_id:1},{unique:true});
