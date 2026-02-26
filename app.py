from flask import Flask, render_template, request, redirect, url_for
from ultralytics import YOLO
import cv2
import os
import random
import pandas as pd
from datetime import datetime


import pymysql
pymysql.install_as_MySQLdb()
import MySQLdb
# -------------------------LOADING THE TRAINED MODELS -----------------------------------------------

gmail_list=[]
password_list=[]
gmail_list1=[]
password_list1=[]

from email_sender import otp_sender

import pickle


app = Flask(__name__)

# Load YOLO model
model = YOLO("yolov8n.pt")

# Dummy locations
locations = ["Park Street", "MG Road", "Main Market", "City Center", "Near School"]

# CSV database
csv_file = "violations.csv"
if not os.path.exists(csv_file):
    df = pd.DataFrame(columns=["ID", "Date", "Time", "Location", "Person", "Bag", "Vehicle", "Vehicle_Type", "Fine"])
    df.to_csv(csv_file, index=False)


@app.route("/")
def index():
    return render_template("login44.html")

@app.route('/register2',methods=['POST',"GET"])
def register2():
    return render_template('register44.html') 

@app.route('/logedin',methods=['POST'])
def logedin():
    
    int_features3 = [str(x) for x in request.form.values()]
    print(int_features3)
    logu=int_features3[0]
    passw=int_features3[1]
    

    name =int_features3[0]

    # Save to a file
    with open("name.pkl", "wb") as f:
        pickle.dump(name, f)

   # if int_features2[0]==12345 and int_features2[1]==12345:

    import MySQLdb


# Open database connection
    db = MySQLdb.connect("localhost","root","","ddbb" )

# prepare a cursor object using cursor() method
    cursor = db.cursor()
    cursor.execute("SELECT user FROM user_register")
    result1=cursor.fetchall()
              #print(result1)
              #print(gmail1)
    for row1 in result1:
                      print(row1)
                      print(row1[0])
                      gmail_list.append(str(row1[0]))
                      
                      #gmail_list.append(row1[0])
                      #value1=row1
                      
    print(gmail_list)
    

    cursor1= db.cursor()
    cursor1.execute("SELECT password FROM user_register")
    result2=cursor1.fetchall()
              #print(result1)
              #print(gmail1)
    for row2 in result2:
                      print(row2)
                      print(row2[0])
                      password_list.append(str(row2[0]))
                      
                      #gmail_list.append(row1[0])
                      #value1=row1
                      
    print(password_list)
    print(gmail_list.index(logu))
    print(password_list.index(passw))
    
    if gmail_list.index(logu)==password_list.index(passw):
        return render_template('index.html')
    else:
        return jsonify({'result':'use proper  gmail and password'})
                  
                                               
@app.route('/register',methods=['POST'])
def register():
    

    int_features2 = [str(x) for x in request.form.values()]
    #print(int_features2)
    #print(int_features2[0])
    #print(int_features2[1])
    r1=int_features2[0]
    print(r1)
    
    r2=int_features2[1]
    print(r2)
    logu1=int_features2[0]
    passw1=int_features2[1]
        
    

    

   # if int_features2[0]==12345 and int_features2[1]==12345:

    import MySQLdb


# Open database connection
    db = MySQLdb.connect("localhost","root",'',"ddbb" )

# prepare a cursor object using cursor() method
    cursor = db.cursor()
    cursor.execute("SELECT user FROM user_register")
    result1=cursor.fetchall()
              #print(result1)
              #print(gmail1)
    for row1 in result1:
                      print(row1)
                      print(row1[0])
                      gmail_list1.append(str(row1[0]))
                      
                      #gmail_list.append(row1[0])
                      #value1=row1
                      
    print(gmail_list1)
    if logu1 in gmail_list1:
                      return jsonify({'result':'this gmail is already in use '})  
    else:

                  #return jsonify({'result':'this  gmail is not registered'})
              

# Prepare SQL query to INSERT a record into the database.
                  sql = "INSERT INTO user_register(user,password) VALUES (%s,%s)"
                  val = (r1, r2)
   
                  try:
   # Execute the SQL command
                                       cursor.execute(sql,val)
   # Commit your changes in the database
                                       db.commit()
                  except:
   # Rollback in case there is any error
                                       db.rollback()

# disconnect from server
                  db.close()
                 # return jsonify({'result':'succesfully registered'})
                  return render_template('login44.html')






@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        if "image" not in request.files:
            return "No file uploaded", 400
        file = request.files["image"]
        if file.filename == "":
            return "No file selected", 400

        img_path = os.path.join("static", file.filename)
        file.save(img_path)

        # Run YOLO detection
        results = model(img_path)[0]

        # Initialize detection flags
        person_detected = True
        bag_detected = True
        vehicle_detected = False
        vehicle_type = None

        for r in results.boxes.data.tolist():
            x1, y1, x2, y2, score, class_id = r
            class_id = int(class_id)
            # YOLO class names for COCO dataset (assuming default)
            if class_id == 0:  # person
                person_detected = True
            elif class_id == 26:  # backpack/bag
                bag_detected = False
            elif class_id in [2, 3, 5, 7, 6, 1]:  # car, motorcycle, bus, truck, bicycle, etc.
                vehicle_detected = True
                vehicle_type = model.names[class_id]

        # Only save if person detected
        if person_detected:
            fine = random.randint(500, 1000)
            location = random.choice(locations)
            now = datetime.now()
            date = now.strftime("%Y-%m-%d")
            time = now.strftime("%H:%M:%S")
            # Load patient name/id from pickle
            with open("name.pkl", "rb") as f:
                    patient_id = pickle.load(f)

            print("Patient ID:", patient_id)
            # Save to CSV
            df = pd.read_csv(csv_file)
            new_row = pd.DataFrame([{
                "ID": patient_id,
                "Date": date,
                "Time": time,
                "Location": location,
                "Person": person_detected,
                "Bag": bag_detected,
                "Vehicle": vehicle_detected,
                "Vehicle_Type": vehicle_type,
                "Fine": fine
            }])

            df = pd.concat([df, new_row], ignore_index=True)

           # otp_sender("the punsihment added for breaking rule and throwing garbage is -- "+str(fine)+",and the date is  -- "+str(date)+"and ",patient_id)
            alert_message = (
                f"On {date} at {time}, an incident was recorded at {location}. "
                f"Person detected: {person_detected}. "
                f"{'A bag was detected.' if bag_detected else 'No bag was detected.'} "
                f"{'A vehicle was detected, type: ' + vehicle_type + '.' if vehicle_detected else 'No vehicle was detected.'} "
                f"The fine imposed for violating the rules and throwing garbage is {fine}. "
                f"Patient ID associated with this incident is {patient_id}. "
                f"Please take the necessary action promptly."
            )

            # Send alert
            otp_sender(alert_message, patient_id)

            df.to_csv(csv_file, index=False)

        return render_template("result.html", img_path=img_path, person=person_detected,
                               bag=bag_detected, vehicle=vehicle_detected, vehicle_type=vehicle_type,
                               fine=fine if person_detected and bag_detected else 0)
    return render_template("upload.html")


if __name__ == "__main__":
    app.run(debug=True)
