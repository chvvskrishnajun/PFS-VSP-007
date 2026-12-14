'''
Email Automation using python-->set up gmail app password (2-step Verification on)
---->We create a project specific Password

We will be using SMTP Library(Simple Mail Transfer Protocol)
'''
import smtplib
#Now we need to connect  to the server-->Gmail
server = smtplib.SMTP("smtp.gmail.com",587)
print(server)
#Start the connection
server.starttls()
#Now give your login credentials
server.login("vvskch1@gmail.com","fsae qdig kesw mhff")
print("success")
#give your desired message
message="This is the First mail sent using Python"
server.sendmail("vvskch1@gmail.com","vinaysambana1@gmail.com",message)
server.close()
print("mail.sent")
