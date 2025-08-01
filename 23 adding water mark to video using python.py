from moviepy.editor import *

clip = VideoFileClip("finalvideos.mp4").subclip(0,17)

txt_clip = TextClip("syed haider ali",fontsize=50,color="Black")
txt_clip = txt_clip.set_position("center").set_duration(13)

video = CompositeVideoClip([clip,txt_clip])

video.write_videofile("testWatrmark.mp4")
