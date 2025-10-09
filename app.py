from flask import Flask,render_template,Response,request,jsonify
from ultralytics import YOLO
import cv2
import smtplib
from email.message import EmailMessage
import imghdr
from datetime import datetime
from threading import Thread
from dotenv import load_dotenv
import os

load_dotenv()

app=Flask(__name__)
cam=None
running=False
model=YOLO("proj-(HMS)/train/best.pt")
email=''
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")

def gen_fr():
    global running, cam
    cam=cv2.VideoCapture(0)
    count=0

    while running:
        ret,fr=cam.read()
        if not ret:
            break

        fr=cv2.flip(fr,1)
        result=model(fr,conf=0.7)
        for res in result:
            if res.boxes:
                count+=1
            else:
                count=0
        pic=result[0].plot()
        _,buffer=cv2.imencode('.jpg',pic)
        pic=buffer.tobytes()
        if count==10:
            send_mail(pic,datetime.now())
            count=0

        yield(b'--frame\r\n'
                b'Content-Type: image/jpeg\r\n\r\n' + pic + b'\r\n')

    cam.release()

def send_mail(fr,dt):
    global email
    print("FIRE DETECTED")

    msg=EmailMessage()

    msg['Subject']='‼️‼️ALERT‼️‼️'
    msg['From']=EMAIL_USER
    msg['To']=email
    msg.set_content(f"""Dear User,

This is an urgent alert from your fire detection monitoring system.

Fire has been detected at [{dt.strftime("%Y-%m-%d %H:%M:%S")}] — please verify immediately to ensure safety.

Attached is the latest image captured from the monitoring feed.

Stay safe!

Regards,
Fire Monitoring Team """)

    msg.add_attachment(fr, maintype='image', subtype='jpeg', filename='fire_alert.jpg')

    with smtplib.SMTP('smtp.gmail.com',587) as con:
        con.ehlo()
        con.starttls()
        con.login(EMAIL_USER,EMAIL_PASS)
        con.send_message(msg)
        con.quit()

    print('MSG SENT')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video')
def video():
    if not running:
        return 'video not running',404
    return Response(gen_fr(),
    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/email',methods=['POST'])
def email():
    global email
    data =request.get_json()
    email=data.get('email','')
    return jsonify({'email':email})

@app.route('/toggle_video',methods=['POST'])
def toggle_video():
    global running
    running=not running
    return jsonify({'running':running})

if __name__=="__main__":
    app.run(debug=True)