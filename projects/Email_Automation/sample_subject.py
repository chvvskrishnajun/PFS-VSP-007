'''
Now we will be using python email package librabry to
add subject and to adress in the mail...
'''
import smtplib
import email
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
#give from adress,to address,subject
From="vvskch1@gmail.com"
To ="vinaysambana1@gmail.com"
Subject="Python Full Stack with Ai Classes"
msg=MIMEMultipart()
print(msg)
msg['From']=From
msg['To']= To
msg['subject']=Subject
body="Hope You Guys are following Python Classes,make sure to practice"
msg.attach(MIMEText(body))
#entire message to string format
text = msg.as_string()
#same as previous smpt usage
server=smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
server.login(From,"fsae qdig kesw mhff")
server.sendmail(From,To,text)
print("Mail sent")
server.quit()
