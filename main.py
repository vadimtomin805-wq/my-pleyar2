import tkinter as tk
from tkinter import filedialog
from pathlib import Path
import pygame
import json

pygame.mixer.init()
root=tk.Tk()
root.title("MP3 Player")
root.geometry("760x520")
root.configure(bg="#151720")
songs=[]
current=-1
paused=False
data=Path.home()/".mp3player_playlist.json"

def save():
    data.write_text(json.dumps(songs,ensure_ascii=False),encoding="utf8")
def refresh():
    listing.delete(0,tk.END)
    for s in songs: listing.insert(tk.END,Path(s).name)
def add():
    for s in filedialog.askopenfilenames(filetypes=[("MP3","*.mp3")]):
        if s not in songs: songs.append(s)
    refresh(); save()
def play(i=None):
    global current,paused
    if i is not None: current=i
    if not songs: return
    current=max(0,min(current,len(songs)-1))
    try:
        pygame.mixer.music.load(songs[current])
        pygame.mixer.music.play()
        paused=False
        status.config(text=Path(songs[current]).name)
    except Exception:
        status.config(text="Не удалось открыть файл")
def toggle():
    global paused
    if paused: pygame.mixer.music.unpause()
    else: pygame.mixer.music.pause()
    paused=not paused
def remove():
    global current
    sel=listing.curselection()
    if not sel: return
    i=sel[0]
    if i==current:
        pygame.mixer.music.stop()
        status.config(text="Выберите песню")
        current=-1
    songs.pop(i)
    if i<current: current-=1
    refresh(); save()
def volume(v): pygame.mixer.music.set_volume(float(v)/100)
try: songs=json.loads(data.read_text(encoding="utf8"))
except Exception: pass
tk.Label(root,text="MP3 PLAYER",font=("Segoe UI",30,"bold"),bg="#151720",fg="white").pack(pady=20)
bar=tk.Frame(root,bg="#151720"); bar.pack(fill="x",padx=35)
def btn(parent,text,cmd):
    b=tk.Button(parent,text=text,command=cmd,bg="#30364a",fg="white",activebackground="#555e80",relief="flat",font=("Segoe UI",12),padx=12,pady=8)
    b.pack(side="left",padx=5); return b
btn(bar,"＋ Добавить",add); btn(bar,"Удалить",remove)
listing=tk.Listbox(root,bg="#202431",fg="white",selectbackground="#5268c7",relief="flat",font=("Segoe UI",13),height=9)
listing.pack(fill="both",expand=True,padx=40,pady=15)
listing.bind("<Double-Button-1>",lambda e:play(listing.nearest(e.y)))
status=tk.Label(root,text="Выберите песню",bg="#151720",fg="#aeb9d6",font=("Segoe UI",12)); status.pack(pady=8)
controls=tk.Frame(root,bg="#151720"); controls.pack()
btn(controls,"⏮",lambda:play(current-1)); btn(controls,"▶ Play",lambda:play(listing.curselection()[0] if listing.curselection() else current)); btn(controls,"⏯",toggle); btn(controls,"⏭",lambda:play(current+1))
vol=tk.Scale(root,from_=0,to=100,orient="horizontal",command=volume,bg="#151720",fg="white",highlightthickness=0); vol.set(80); vol.pack()
refresh()
root.mainloop()
