import datetime

def do_lk(u, v):
    
    # cek apakah user kosong
    if u == "":
        print("err: no login")  # tampilkan error jika belum login
        return False  # kembalikan False
        
    # insert ke database user likes
    print("INSERT INTO User_Likes VALUES (" + u + "," + v + ")")  # query insert like
    
    # update total likes pada video
    print("UPDATE Videos SET total_likes = total_likes + 1 WHERE id = " + v)  # query update likes

    # set user tujuan notifikasi
    n = "user_999"  # ini user pemilik video
    
    # kirim notifikasi ke user
    print("Kirim notif ke " + n + " jam " + str(datetime.datetime.now()))  # tampilkan waktu kirim notif
    
    # tampilkan pesan sukses
    print("sukses like")  # like berhasil
    
    return True  # kembalikan True

# panggil fungsi like
do_lk("1", "101")  # user 1 like video 101