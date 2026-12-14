#email package library along with file atachment in the mail...
import smtplib
import email
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os
#give from adress,to address,subject
From="vvskch1@gmail.com"
To ="vinaysambana1@gmail.com"
Subject="Python Full Stack with Ai Classes"
app_password="fsae qdig kesw mhff"
body="In this project we will understand how pytoh is useful in life"
msg=MIMEMultipart()
#print(msg)
msg['From']=From
msg['To']= To
msg['subject']=Subject
#now we need to attach a file
attatch="file_attatch.py"
msg.attach(MIMEText(body))
#now we need to get the file headers
part=MIMEBase('appication','octet-stream')
#print(part)
part.set_payload(open(attatch,'rb').read())
#once we set playload we need encode the data...
encoders.encode_base64(part)
part.add_header('Content-Disposition','attachment;filename="%s"'
                %(os.path.basename(attatch)))
msg.attach(part)
#entire message to string format
text = msg.as_string()
#same as previous smpt usage
server=smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
server.login(From,"fsae qdig kesw mhff")
server.sendmail(From,To,text)
print("Mail sent")
server.quit()

#Task:Bulk mails using python--->Use csv moduel to read mails from
#.cvv file and send mails to multipleusers
