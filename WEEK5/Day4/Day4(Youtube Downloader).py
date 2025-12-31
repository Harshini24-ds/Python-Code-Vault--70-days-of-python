#youtube downloader
#import pytube
#from pytube import YouTube
#data=input("Enter the link of the youtube video: ")
#utube=pytube.YouTube(data)
#utube.streams.get_highest_resolution().download()

import yt_dlp

url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

ydl_opts = {}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])

