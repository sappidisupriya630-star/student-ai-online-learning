def generate_recommendation(data):
    subject = data.get("subject", "").strip().lower()
    preference = data.get("preference", "").strip().lower()

    video_library = {
        "python": "https://www.youtube.com/embed/rfscVS0vtbw",
        "java": "https://www.youtube.com/embed/eIrMbAQSU34",
        "c": "https://www.youtube.com/embed/KJgsSFOSQv0",
        "cpp": "https://www.youtube.com/embed/vLnPwxZdW4Y",
        "javascript": "https://www.youtube.com/embed/PkZNo7MFNFg",
        "html": "https://www.youtube.com/embed/qz0aGYrrlhU",
        "css": "https://www.youtube.com/embed/yfoY53QXEnI",
        "react": "https://www.youtube.com/embed/bMknfKXIFA8",
        "node": "https://www.youtube.com/embed/TlB_eWDSMt4",
        "sql": "https://www.youtube.com/embed/7S_tz1z_5bA",
        "maths": "https://www.youtube.com/embed/aircAruvnKk",
        "science": "https://www.youtube.com/embed/b1t41Q3xRM8"
    }

    if preference == "video" and subject in video_library:
        return {
            "course": f"{subject.title()} Complete Course",
            "duration": "6 Weeks",
            "priority": "High",
            "resources": "Video-Based Learning",
            "video_url": video_library[subject]
        }

    return {
        "course": "General Study Plan",
        "duration": "4 Weeks",
        "priority": "Medium",
        "resources": "Mixed Learning Materials"
    }