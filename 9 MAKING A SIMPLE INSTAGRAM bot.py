from instabot import Bot
bot = Bot()
bot.login(username="jone_python08",password="Gaurav29@")
bot.follow('sahilsyed072')
bot.upload_photo("c:/Users/Tasawar Shah/Desktop/OIG4.jfif",captions="i love wscubetech")
bot.unfollow("wscubetechindia")
bot.send_message("i love python",["sahilsyed072","wscubetechindia"])
followers=bot.get_user_followers("jone_python08")
for follower in followers:
    print(bot.get_user_info(follower))
    
following=bot.get_user-following("jone_python08")
for Following in following:
    print(bot.get_user_imfo(Following))
