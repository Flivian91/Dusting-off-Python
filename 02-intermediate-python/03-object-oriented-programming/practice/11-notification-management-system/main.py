from models import Notification, EmailNotification, PriorityEmailNotification, SMSNotification, process_notification

def main():
    notification = SMSNotification("Flivian", "I love you flivian")
    
    print(process_notification(notification))
    
if __name__ == "__main__":
    main()