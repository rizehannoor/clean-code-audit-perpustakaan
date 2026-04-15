from clean_code.model import save_user_like, update_video_likes, get_video_owner
from clean_code.service import send_notification

def is_logged_in(user_id):
    return user_id != ""

def like_video(user_id, video_id):
    if not is_logged_in(user_id):
        print("User belum login")
        return False

    try:
        save_user_like(user_id, video_id)
        update_video_likes(video_id)

        owner = get_video_owner(video_id)
        send_notification(owner)

        print("Like berhasil")
        return True

    except Exception as e:
        print("Error:", e)
        return False