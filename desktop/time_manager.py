import tkinter as tk
from tkinter import messagebox
from datetime import datetime

class TimeManager:
    def __init__(self, root):
        self.root = root
        root.title("ChronoTrack Desktop")
        root.geometry("420x280")
        root.configure(bg="#0b1422")
        self.started = None
        tk.Label(root, text="CHRONOTRACK", bg="#0b1422", fg="#00d9ff",
                 font=("Arial", 18, "bold")).pack(pady=18)
        self.activity = tk.Entry(root, font=("Arial", 12), width=30)
        self.activity.insert(0, "Focused work")
        self.activity.pack(pady=10)
        self.status = tk.Label(root, text="Ready for a focus session", bg="#0b1422",
                               fg="white", font=("Arial", 11))
        self.status.pack(pady=12)
        tk.Button(root, text="Start", command=self.start, bg="#00d9ff",
                  fg="#06111c", width=14).pack(pady=5)
        tk.Button(root, text="Stop", command=self.stop, bg="#1d3552",
                  fg="white", width=14).pack(pady=5)
    def start(self):
        if self.started:
            messagebox.showinfo("ChronoTrack", "A session is already running.")
            return
        self.started = datetime.now()
        self.status.config(text="Started at " + self.started.strftime("%H:%M:%S"))
    def stop(self):
        if not self.started:
            messagebox.showinfo("ChronoTrack", "No active session.")
            return
        minutes = max(1, int((datetime.now()-self.started).total_seconds()//60))
        messagebox.showinfo("Session complete", f"{self.activity.get()} · {minutes} minutes")
        self.started = None
        self.status.config(text="Session completed")

if __name__ == "__main__":
    window = tk.Tk()
    TimeManager(window)
    window.mainloop()
