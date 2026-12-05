# auto_reel.py - @zindagi.info - Sirf Zindagi / Motivation / Love - FULL AUTO + FREE
import os, random, requests, textwrap, time
from PIL import Image, ImageDraw
import subprocess

IG_USER_ID = os.environ.get("IG_USER_ID")
ACCESS_TOKEN = os.environ.get("ACCESS_TOKEN")

QUOTES = [
    "Zindagi me haar wo nahi jo gir jaye, haar wo hai jo uthna chhod de",
    "Jo tumhe sach me chahega, wo tumhari khamoshi bhi samajh lega",
    "Waqt sabka aata hai, bas sabar rakhna seekh lo",
    "Pyar me dhokha nahi, log dhokebaaz hote hain",
    "Akele chalna seekh lo, zindagi me koi saath nahi deta",
    "Sapne wo nahi jo neend me aaye, sapne wo hain jo neend na aane de",
    "Zindagi ek kitab hai, har din ek naya panna hai",
    "Jisne dukh me saath diya, wahi apna hai",
    "Mohabbat me jeetne wale ko duniya yaad rakhti hai",
    "Khud pe bharosa rakho, duniya to bas tamasha dekhti hai",
    "Zindagi me pyaar se bada koi dhan nahi",
    "Jo chala gaya usko jaane do, jo aayega wo behtar hoga",
    "Dil tootna bhi zaroori hai, tabhi zindagi samajh aati hai",
    "Kamyabi ka raasta akelapan se hi guzarta hai",
    "Zindagi me sab kuch milega, bas himmat mat haarna",
]

def get_trending():
    if random.random() < 0.7:
        return {"title": random.choice(QUOTES), "type": "quote"}
    try:
        feeds = [
            "https://news.google.com/rss/search?q=Love%20story%20viral%20Hindi&hl=hi&gl=IN&ceid=IN:hi",
            "https://news.google.com/rss/search?q=Motivation%20life%20story&hl=hi&gl=IN&ceid=IN:hi",
            "https://news.google.com/rss/search?q=Zindagi%20viral%20story&hl=hi&gl=IN&ceid=IN:hi",
        ]
        url = random.choice(feeds)
        r = requests.get("https://api.allorigins.win/get?url=" + requests.utils.quote(url), timeout=20)
        j = r.json()
        import xml.etree.ElementTree as ET
        root = ET.fromstring(j['contents'])
        items = []
        for it in root.findall(".//item")[:5]:
            t = it.find("title").text if it.find("title") is not None else ""
            if t:
                items.append({"title": t, "type": "news"})
        if items:
            return random.choice(items)
    except Exception as e:
        print("Feed fail, quote use kar rahe:", e)
    return {"title": random.choice(QUOTES), "type": "quote"}

def make_reel(news):
    W, H = 1080, 1920
    if "Pyar" in news['title'] or "Mohabbat" in news['title'] or "Dil" in news['title'] or "Love" in news['title']:
        bg_color = random.choice([(180,20,120),(220,38,38),(124,58,237)])
        emoji = "❤️"
        tag = "LOVE • DIL KI BAAT"
    else:
        bg_color = random.choice([(5,46,22),(2,132,199),(0,100,0)])
        emoji = "🔥"
        tag = "MOTIVATION • ZINDAGI"
    img = Image.new("RGB", (W, H), bg_color)
    draw = ImageDraw.Draw(img)
    draw.rectangle([0,0,W,280], fill=(0,0,0))
    draw.text((60,70), f"{emoji} {tag}", fill=(255,255,255))
    draw.text((60,150), "ZINDAGI.INFO", fill=(255,200,0))
    draw.text((80,400), "RUK JA... 👇", fill=(255,255,0))
    draw.text((80,480), "Ye Line Tere Liye Hai...", fill=(255,255,255))
    title = news['title']
    if len(title) > 110:
        title = title[:110] + "..."
    lines = textwrap.wrap(title, width=20)
    y = 700
    for line in lines[:6]:
        draw.text((80, y), line, fill=(255,255,255))
        y += 130
    draw.text((80, y+40), "— zindagi.info", fill=(255,200,0))
    draw.rectangle([0,H-450,W,H], fill=(255,255,255))
    draw.text((80,H-380), "👉 FOLLOW @ZINDAGI.INFO", fill=(0,0,0))
    draw.text((80,H-280), "Roz Aisi Dil Wali Reels Ke Liye", fill=(100,100,100))
    draw.text((80,H-180), "❤️ Like • 💬 Comment • ↗️ Share", fill=(180,20,120))
    img.save("frame.jpg", quality=95)
    cmd = ["ffmpeg","-y","-loop","1","-i","frame.jpg","-t","15","-vf","scale=1080:1920,zoompan=z='min(zoom+0.0015,1.5)':d=375:s=1080x1920:fps=25","-c:v","libx264","-pix_fmt","yuv420p","reel.mp4"]
    subprocess.run(cmd)
    print("✅ Reel ban gayi:", news['title'])
    return "reel.mp4"

def post_to_insta(video_path, news):
    caption = f"""{news['title']}

❤️ Agar dil ko lagi ho to Like karo
💬 Comment me batao - Ye baat sach hai ya nahi?
↗️ Apne us dost ko bhejo jise ye sunna chahiye

👉 Follow @zindagi.info
🌐 zindagi.info

#ZindagiInfo #Zindagi #Motivation #Love #DilKiBaat #Pyar #SadShayari #MotivationalQuotes #ViralReels #Trending #Reels #HindiShayari #LifeQuotes
"""
    import cloudinary.uploader
    cloudinary.config(cloud_name=os.environ.get("CLOUD_NAME"), api_key=os.environ.get("CLOUD_KEY"), api_secret=os.environ.get("CLOUD_SECRET"))
    up = cloudinary.uploader.upload(video_path, resource_type="video")
    video_url = up['secure_url']
    url1 = f"https://graph.facebook.com/v18.0/{IG_USER_ID}/media"
    data1 = {"video_url": video_url, "caption": caption, "media_type": "REELS", "access_token": ACCESS_TOKEN}
    r1 = requests.post(url1, data=data1)
    print("Container:", r1.text)
    container_id = r1.json().get("id")
    if not container_id:
        print("❌ Container fail")
        return
    time.sleep(30)
    url2 = f"https://graph.facebook.com/v18.0/{IG_USER_ID}/media_publish"
    data2 = {"creation_id": container_id, "access_token": ACCESS_TOKEN}
    r2 = requests.post(url2, data=data2)
    print("Publish:", r2.text)
    print("🎉 REEL POST HO GAYI @zindagi.info pe!")

if __name__ == "__main__":
    news = get_trending()
    print("Trending:", news)
    video = make_reel(news)
    post_to_insta(video, news)
