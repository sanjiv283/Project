import tkinter as tk
from tkinter import messagebox, filedialog, scrolledtext
import json
import os


DATA_FILE = "exam_data.json"
USERS_FILE = "users.json"

default_data = {
    "timetable": "",
    "grades": "",
    "curriculum": "...",
    "venue": "PRP 111",
    "timing": "9:00 AM - 12:00 PM"
}

RULES_TEXT = (
    "1. Reach exam venue 30 minutes early.\n"
    "2. Carry your ID card.\n"
    "3. Mobile phones and smart watches are prohibited.\n"
    "4. Follow invigilator’s instructions.\n"
    "5. If caught doing malpractice will result in debarrment.\n"
    "6. Maintain silence in the hall.\n"
    "7. Bring your own stationery items."
)

default_users = {
    "admin": "1234"
}

def load_json(file_path, default_data):
    if not os.path.exists(file_path):
        with open(file_path, "w") as f:
            json.dump(default_data, f, indent=4)
        return default_data
    with open(file_path, "r") as f:
        return json.load(f)

def save_json(file_path, data):
    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)

class ExamPortal:
    def __init__(self, root):
        self.root = root
        self.root.configure(bg="#2b97fb")
        self.root.title("Admin Examination Portal")
        self.root.geometry("600x400")
        self.data = load_json(DATA_FILE, default_data)
        self.users = load_json(USERS_FILE, default_users)
        self.login_page()


    def login_page(self):
        self.clear()
        tk.Label(self.root, text="Admin Login", font=("Times New Roman", 18, "bold"),bg="#fb3d2b").pack(pady=20)

        tk.Label(self.root, text="Username:").pack()
        self.username_entry = tk.Entry(self.root)
        self.username_entry.pack(pady=5)

        tk.Label(self.root, text="Password:").pack()
        self.password_entry = tk.Entry(self.root, show="*")
        self.password_entry.pack(pady=5)

        tk.Button(self.root, text="Login", width=15, bg="#4CAF50", fg="white",
                  command=self.check_login).pack(pady=10)
        tk.Button(self.root, text="Register New Admin", width=20, bg="#2196F3", fg="white",
                  command=self.register_page).pack(pady=10)

    def check_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        if username in self.users and self.users[username] == password:
            messagebox.showinfo("Success", f"Welcome {username}!")
            self.homepage(username)
        else:
            messagebox.showerror("Error", "Invalid username or password")

    def register_page(self):
        self.clear()
        tk.Label(self.root, text="Register New Admin", font=("Segoe UI", 18, "bold")).pack(pady=20)

        tk.Label(self.root, text="Create Username:").pack()
        self.new_username = tk.Entry(self.root)
        self.new_username.pack(pady=5)

        tk.Label(self.root, text="Create Password:").pack()
        self.new_password = tk.Entry(self.root, show="*")
        self.new_password.pack(pady=5)

        tk.Button(self.root, text="Register", width=15, bg="#4CAF50", fg="white",
                  command=self.save_new_user).pack(pady=10)
        tk.Button(self.root, text="Back to Login", width=15, bg="#f44336", fg="white",
                  command=self.login_page).pack(pady=10)

    def save_new_user(self):
        username = self.new_username.get()
        password = self.new_password.get()

        if username.strip() == "" or password.strip() == "":
            messagebox.showerror("Error", "Username or Password cannot be empty")
            return

        if username in self.users:
            messagebox.showerror("Error", "Username already exists")
            return

        self.users[username] = password
        save_json(USERS_FILE, self.users)
        messagebox.showinfo("Success", "New admin registered")
        self.login_page()


    def homepage(self, username):
        self.clear()
        tk.Label(self.root, text=f"Welcome, {username}", font=("Segoe UI", 18, "bold")).pack(pady=20)

        tk.Button(self.root, text="View / Upload Timetable", width=25, bg="#2196F3", fg="white",
                  command=self.view_timetable).pack(pady=5)
        tk.Button(self.root, text="Upload Exam Grades", width=25, bg="#9C27B0", fg="white",
                  command=self.upload_grades).pack(pady=5)
        tk.Button(self.root, text="View Curriculum", width=25, bg="#FF9800", fg="white",
                  command=self.view_curriculum).pack(pady=5)
        tk.Button(self.root, text="Exam Rules", width=25, bg="#607D8B", fg="white",
                  command=self.view_rules).pack(pady=5)
        tk.Button(self.root, text="Exam Venues & Timings", width=25, bg="#795548", fg="white",
                  command=self.view_venue).pack(pady=5)
        tk.Button(self.root, text="Exit (Logout)", width=25, bg="#f44336", fg="white",
                  command=self.logout).pack(pady=20)


    def view_timetable(self):
        self.clear()
        tk.Label(self.root, text="Exam Timetable", font=("Segoe UI", 16, "bold")).pack(pady=10)
        self.text_box = scrolledtext.ScrolledText(self.root, width=70, height=10)
        self.text_box.pack(pady=10)
        self.text_box.insert(tk.END, self.data["timetable"])

        tk.Button(self.root, text="Upload from File", bg="#2196F3", fg="white",
                  command=self.upload_timetable_file).pack(pady=5)
        tk.Button(self.root, text="Save Timetable", bg="#4CAF50", fg="white",
                  command=self.save_timetable).pack(pady=5)
        tk.Button(self.root, text="Back", bg="#f44336", fg="white",
                  command=lambda: self.homepage("Admin")).pack(pady=10)

    def upload_timetable_file(self):
        file_path = filedialog.askopenfilename(title="Select Timetable File", filetypes=[("Text Files", "*.txt")])
        if file_path:
            with open(file_path, "r") as f:
                content = f.read()
            self.text_box.delete("1.0", tk.END)
            self.text_box.insert(tk.END, content)

    def save_timetable(self):
        self.data["timetable"] = self.text_box.get("1.0", tk.END).strip()
        save_json(DATA_FILE, self.data)
        messagebox.showinfo("Saved", "Timetable updated successfully!")

    def upload_grades(self):
        self.clear()
        tk.Label(self.root, text="Upload Exam Grades", font=("Segoe UI", 16, "bold")).pack(pady=10)
        self.grade_box = scrolledtext.ScrolledText(self.root, width=70, height=10)
        self.grade_box.pack(pady=10)
        self.grade_box.insert(tk.END, self.data["grades"])

        tk.Button(self.root, text="Save Grades", bg="#4CAF50", fg="white",
                  command=self.save_grades).pack(pady=5)
        tk.Button(self.root, text="Back", bg="#f44336", fg="white",
                  command=lambda: self.homepage("Admin")).pack(pady=10)

    def save_grades(self):
        self.data["grades"] = self.grade_box.get("1.0", tk.END).strip()
        save_json(DATA_FILE, self.data)
        messagebox.showinfo("Saved", "Grades uploaded successfully!")


    def view_curriculum(self):
        self.clear()
        tk.Label(self.root, text="Upcoming Exam Curriculum", font=("Segoe UI", 16, "bold")).pack(pady=10)
        self.curriculum_box = scrolledtext.ScrolledText(self.root, width=70, height=15)
        self.curriculum_box.pack(pady=10)
        self.curriculum_box.insert(tk.END, self.data.get("curriculum", ""))
        tk.Button(self.root, text="Save Curriculum", bg="#4CAF50", fg="white",
                command=self.save_curriculum).pack(pady=5)
        tk.Button(self.root, text="Back", bg="#f44336", fg="white",
                command=lambda: self.homepage("Admin")).pack(pady=10)
    
    def save_curriculum(self):
        self.data["curriculum"] = self.curriculum_box.get("1.0", tk.END).strip()
        save_json(DATA_FILE, self.data)
        messagebox.showinfo("Saved", "Curriculum updated successfully!")

    def view_rules(self):
        self.clear()
        tk.Label(self.root, text="Exam Rules to be Followed", font=("Segoe UI", 16, "bold")).pack(pady=10)
        tk.Label(self.root, text=RULES_TEXT, justify="left", font=("Segoe UI", 12), bg="white").pack(pady=10)
        tk.Button(self.root, text="Back", bg="#f44336", fg="white",
                  command=lambda: self.homepage("Admin")).pack(pady=10)

    def view_venue(self):
        self.clear()
        tk.Label(self.root, text="Exam Venue & Timings", font=("Segoe UI", 16, "bold")).pack(pady=10)
        tk.Label(self.root, text=f"Venue: {self.data['venue']}", font=("Segoe UI", 12)).pack(pady=5)
        tk.Label(self.root, text=f"Timing: {self.data['timing']}", font=("Segoe UI", 12)).pack(pady=5)
        tk.Button(self.root, text="Back", bg="#f44336", fg="white",
                  command=lambda: self.homepage("Admin")).pack(pady=20)

    def logout(self):
        self.clear()
        messagebox.showinfo("Logout", "Logged out")
        self.login_page()

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = ExamPortal(root)
    root.mainloop()