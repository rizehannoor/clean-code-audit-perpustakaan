def save_user_like(user_id, video_id):
    print(f"DB: INSERT like (user_id={user_id}, video_id={video_id})")

def update_video_likes(video_id):
    print(f"DB: UPDATE total_likes +1 WHERE video_id={video_id}")

def get_video_owner(video_id):
    return "creator_123"