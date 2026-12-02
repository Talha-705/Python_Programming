from pytube import YouTube

try:
    url = input("Enter YouTube video URL: ").strip().split("?")[0]  # Removes any query string
    yt = YouTube(url)
    yt.streams.first().download()
    print("Download complete.")
except Exception as e:
    print("Error occurred:", e)