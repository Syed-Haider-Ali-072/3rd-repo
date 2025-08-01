from moviepy.editor import *

clip = VideoFileClip("DSAY2315.MP4")

# clip.save_frame("Test2.jpg",t=10)
clip = clip.margin(60)

clip.write_videofile("new_margin.mp4")