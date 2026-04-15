import datetime

def send_notification(user_id):
    time = datetime.datetime.now()
    print(f"Notif ke {user_id} pada {time}")