#script to download youtube videos, both single and playlists

from pytubefix import YouTube
import tkinter as tk
from tkinter import filedialog




def download_vid(url, save_path):
    try:
            
        #create a youtube object with the url

        yt = YouTube(url)

        #select the desired stream and resolution

        stream = yt.streams.filter(progressive=True, file_extension='mp4')
        highest_resolution = stream.get_highest_resolution()
        highest_resolution.download(output_path =save_path)

        print('video downloaded successfully!')
    except Exception as e:
        print(f'Error occured: {e}')    


def open_file_dialog():
    folder = filedialog.askdirectory()
    
    if folder:
        print(f'selected folder: {folder}')
        
    return folder


if __name__ == '__main__':

    root = tk.Tk()
    root.withdraw()
    
    url = input('Enter the url of the video/playlist you want to download: ')
    
    save_path = open_file_dialog()
    
    if  save_path:
        print('started download....')
        download_vid(url, save_path)
    
    else:
        print('Invalid save location')
       
    