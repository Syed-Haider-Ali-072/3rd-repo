from moviepy.editor import *
clip_1 = VideoFileClip("Test-W1.MP4")
clip_2 = VideoFileClip("Test-W1.MP4")
clip_3 = VideoFileClip("Test-W1.MP4")
clip_4 = VideoFileClip("Test-W1.MP4")

comb = clips_array([[clip_1,clip_2],
                    [clip_3,clip_4]])

comb.write_videofile("test1merging4.mp4")