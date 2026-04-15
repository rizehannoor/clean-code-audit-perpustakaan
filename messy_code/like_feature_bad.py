import datetime

def do_lk(u, v):
    
    if u == "":
        print("err: no login")
        return False
        
    print("INSERT INTO User_Likes VALUES (" + u + "," + v + ")")
    print("UPDATE Videos SET total_likes = total_likes + 1 WHERE id = " + v)

    n = "user_999"
    print("Kirim notif ke " + n + " jam " + str(datetime.datetime.now()))
    print("sukses like")
    return True

do_lk("1", "101")