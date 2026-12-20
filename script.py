import yt_dlp
import tkinter as tk

ydl_opts = {
    	"format": "bestvideo+bestaudio/best",
    	"merge_output_format": "mp4",
		}
def retrieveURL():
	try:
		url = entry.get()

		with yt_dlp.YoutubeDL(ydl_opts) as ydl:
			ydl.download([url])

	except:
		text.config( text="INVALID URL OR NOT FOUND", fg="Red", font=("Arial", 15))
		


window = tk.Tk()
window.title("YT DOWNLOADER")
window.geometry("500x200")


entry = tk.Entry(window, width=100)
entry.pack()

button = tk.Button(window, text="Download", command=retrieveURL)
button.pack()

text = tk.Label(window)
text.pack()

window.mainloop()


