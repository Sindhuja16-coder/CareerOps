import tkinter as tk
from tkinter import scrolledtext, messagebox
import requests  # This library lets Python talk to the Cloud
import threading
import time

# --- CONFIGURATION ---
# CONNECT TO YOUR CLOUD SERVER
TRACKER_API = "https://SindhujaOps.pythonanywhere.com/api/jobs"

class IntegratedApp:
    def __init__(self, root):
        self.root = root
        self.root.title("☁️ CareerOps Cloud Agent")
        self.root.geometry("600x400")
        self.root.configure(bg="#1e3c72") # Professional Blue Theme

        # Header
        tk.Label(root, text="CareerOps: Cloud Agent", font=("Segoe UI", 16, "bold"), 
                 bg="#1e3c72", fg="white").pack(pady=15)

        # Instruction
        tk.Label(root, text="Paste your daily jobs below (Format: Company, Role)", 
                 bg="#1e3c72", fg="#aec6cf").pack()

        # Input Box
        self.text_area = scrolledtext.ScrolledText(root, height=8, width=50)
        self.text_area.pack(pady=10)

        # The Magic Button
        self.btn = tk.Button(root, text="🚀 APPLY & TRACK", font=("Segoe UI", 11, "bold"),
                             bg="#4caf50", fg="white", command=self.start_process)
        self.btn.pack(pady=10)

        # Status Log
        self.status_lbl = tk.Label(root, text="System Ready (Connected to Cloud)...", bg="#1e3c72", fg="#ffeb3b")
        self.status_lbl.pack()

    def start_process(self):
        # Run in background so app doesn't freeze
        threading.Thread(target=self.run_automation).start()

    def run_automation(self):
        raw_text = self.text_area.get("1.0", tk.END).strip()
        if not raw_text:
            messagebox.showwarning("Error", "Please paste some jobs first!")
            return

        lines = raw_text.split('\n')
        
        for line in lines:
            if ',' in line:
                # 1. Parse Data
                parts = line.split(',')
                company = parts[0].strip()
                role = parts[1].strip()

                # 2. Update Status
                self.status_lbl.config(text=f"⏳ Sending to Cloud: {company}...")
                time.sleep(1.0) 

                # 3. SEND TO PYTHONANYWHERE (The Cloud Integration)
                try:
                    payload = {"company": company, "role": role}
                    response = requests.post(TRACKER_API, json=payload)
                    
                    if response.status_code == 200:
                        print(f"✅ Uploaded {company} to Cloud Database")
                    else:
                        print(f"⚠️ Error uploading {company}")
                except Exception as e:
                    print(f"❌ Connection Error: {e}")

        self.status_lbl.config(text="🎉 All Jobs Synced to Cloud!")
        messagebox.showinfo("Success", "Jobs have been uploaded to your Dashboard!")

# Run the App
if __name__ == "__main__":
    root = tk.Tk()
    app = IntegratedApp(root)
    root.mainloop()