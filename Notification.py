class Notification:
    def send(self):
        return "this method will send  message"

class EmailNotification(Notification):
    def send(self):
        return "this method will send  message in Email"    

class SmsNotification(Notification):
    def send(self):
        return "this method will send  message in SMS"  
class PushNotification(Notification):
    def send(self):
        return "this method will send  message in Push"


sms=SmsNotification()
print(sms.send())
email=EmailNotification()
print(email.send())
push=PushNotification()
print(push.send())