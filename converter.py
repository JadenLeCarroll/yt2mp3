import yt_dlp 
import os 

def download_youtube_video(url_list):
    # Creates a folder named 'My_MP3s' on the desktop
    desktop_path = os.path.expanduser("~/Desktop/My_MP3s")

    if not os.path.exists(desktop_path): 
        os.makedirs(desktop_path)

    # Setting for high-quality MP3 conversion 
    ydl_opts = {
        'format': 'bestaudio/best', 
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192', # High quality bit rate
        }],
        'outtmpl': f'{desktop_path}/%(title)s.%(ext)s',
        'quiet': False, # Displays a progress bar
    }

    total = len(url_list)
    print(f"Starting download of {total} videos...\n")

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for index, url in enumerate(url_list, start = 1):
            try: 
                print(f"[{index}/{total}] Downloading: {url}")
                ydl.download([url.strip()])
                print(f"\nDownload complete! File saved in {desktop_path}")
            except Exception as e:
                print(f"An error occurred: {e}")
                print(f"Skipping video: {url}")

    print("\nAll downloads complete!")

if __name__ == "__main__":
    raw_input = input("Enter YouTube video URLs (comma-separated):")
    
    if raw_input:
        # Splits input by comma and strips whitespace
        urls = [link.strip() for link in raw_input.split(',') if link.strip()] 
        download_youtube_video(urls)
    else:
        print("No URL(s) provided.")