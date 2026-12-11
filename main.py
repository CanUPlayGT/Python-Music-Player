import tkinter as tk
from tkinter import messagebox
from just_playback import Playback
from tkinter.filedialog import askopenfilename

playback = Playback()

root = tk.Tk()
root.title("Music Player")
root.geometry("300x400") 

music_list_path = []
currently_playing_index = None

def refresh_list():
    music_listbox.delete(0, "end")  # Clear the listbox
    for music in music_list_path:
        music_listbox.insert("end", music)

def pick_file():
    filename = askopenfilename() # show an "Open" dialog box and return the path to the selected file
    music_list_path.append(filename)
    refresh_list()

def remove_music():
    """Removes selected music from the list."""
    try:
        selected_music_index = music_listbox.curselection()[0] 
        music_listbox.delete(selected_music_index) 
        del music_list_path[selected_music_index]
    except IndexError:
        messagebox.showwarning("Warning", "No music selected!") 

play_button_text = tk.StringVar(value="Play Music")
def toggle_music():
    """Plays the selected music."""
    try:
        selected_music_index = music_listbox.curselection()[0]
        if playback.paused:
            playback.resume()
            play_button_text.set("Pause")
        elif playback.playing:
            playback.pause()
            play_button_text.set("Resume")
        else: 
            play_music(selected_music_index)
            play_button_text.set("Pause")
    except IndexError:
        pass
def play_music(index=None):
    if index is not None:
        if playback.playing:
            playback.stop()
        playback.load_file(music_list_path[index])
        playback.play()
        currently_playing_index = index

def on_music_double_click(event):
    play_music(music_listbox.curselection()[0])
    play_button_text.set("Pause")

label = tk.Label(root, text="Music Player")
label.pack()

file_button_frame = tk.Frame(root)
file_button_frame.pack()

add_button = tk.Button(file_button_frame, text="Add Music", command=pick_file)
add_button.grid(row=0, column=0)

remove_button = tk.Button(file_button_frame, text="Remove Music", command=remove_music)
remove_button.grid(row=0, column=1, padx=10)

music_listbox = tk.Listbox(root, width=40, height=15)
music_listbox.pack(pady=10)

music_listbox.bind("<Double-Button-1>", on_music_double_click)

playback_button_frame = tk.Frame(root)
playback_button_frame.pack(pady=10)
previous_button = tk.Button(playback_button_frame, text="prev", command=toggle_music)
previous_button.grid(row=0, column=0)
play_button = tk.Button(playback_button_frame, textvariable=play_button_text, command=toggle_music)
play_button.grid(row=0, column=1)
next_button = tk.Button(playback_button_frame, text="next", command=toggle_music)
next_button.grid(row=0, column=2)

root.mainloop()

#TODO
#1. Add previous and next buttons.
#2. Add functionality to save the playlist to a file and load it back when the application starts.
#3. Add song title, progress bar and volume control.
#4. Add option to display song metadata or rename song instead of displaying the full path in the listbox.