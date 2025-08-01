from moviepy.editor import *

# extracting audio

# clip1 = VideoFileClip("DSAY2315.MP4").subclip(2,20)
# clip1.audio.write_audiofile("Test1.mp3")

# extracting video

# clip1 = VideoFileClip("DSAY2315.MP4").subclip(0,20)
# clip1 = clip1.without_audio()
# clip1.write_videofile("Test-W1.MP4")

# merging audio to video 

main_video = VideoFileClip("Test-W1.MP4")
main_video = main_video.without_audio()
main_audio = AudioFileClip("Test1.mp3")

final_video = main_video.set_audio(main_audio)
final_video.write_videofile("finalvideos.mp4")

