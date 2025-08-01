from moviepy.editor import *

video = VideoFileClip("Test-W1.MP4").subclip(2,7).rotate(180)

video.write_gif("testgif1.gif")

