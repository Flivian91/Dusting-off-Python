
class Notification:
    def __init__(self, recipient, message):
        self.recipient = recipient
        self.message = message
        
    @property
    def recipient(self):
        return self.__recipient
    
    @recipient.setter
    def recipient(self, value):
        if not isinstance(value, str):
            raise TypeError("Recipient must be a string.")
        
        if not value.strip():
            raise ValueError("Recipient cannot be empty.")
        
        self.__recipient = value.strip()
        
    @property
    def message(self):
        return self.__message
    
    @message.setter
    def message(self, value):
        if not isinstance(value, str):
            raise TypeError("Message must be a string.")
        
        if not value.strip():
            raise ValueError("Message cannot be empty.")
        
        self.__message = value.strip()
        
    def to_dict(self):
        return {
            "recipient": self.recipient,
            "message": self.message
        }

class EmailNotification(Notification):
    def get_channel(self):
        return "email"

class PriorityEmailNotification(EmailNotification):
    def get_priority(self):
        return "high"

class SMSNotification(Notification):
    def get_channel(self):
        return "sms"
    
def process_notification(notification):
    if not isinstance(notification, Notification):
        raise TypeError("Expected a Notification Object.")
    
    return notification.to_dict()
