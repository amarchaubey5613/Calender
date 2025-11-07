import tkinter as tk
from tkinter import messagebox, simpledialog
import calendar
from datetime import datetime

class CalendarApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Monthly Calendar with Reminders")
        self.reminders = {}  # Dictionary to store reminders

        self.today = datetime.today()
        self.year = self.today.year
        self.month = self.today.month

        self.draw_calendar()

    def draw_calendar(self):
        cal = calendar.monthcalendar(self.year, self.month)
        month_name = calendar.month_name[self.month]

        tk.Label(self.root, text=f"{month_name} {self.year}", font=("Arial", 16)).grid(row=0, column=0, columnspan=7)

        days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        for i, day in enumerate(days):
            tk.Label(self.root, text=day, font=("Arial", 12)).grid(row=1, column=i)

        for week_num, week in enumerate(cal):
            for day_num, day in enumerate(week):
                if day != 0:
                    btn = tk.Button(self.root, text=str(day), width=5,
                                    command=lambda d=day: self.manage_reminder(d))
                    btn.grid(row=week_num + 2, column=day_num)

    def manage_reminder(self, day):
        date_str = f"{self.year}-{self.month:02d}-{day:02d}"
        reminder = self.reminders.get(date_str, "")

        action = simpledialog.askstring("Reminder", f"Current reminder for {date_str}:\n{reminder}\n\nType 'add', 'view', or 'delete':")
        if action == "add":
            new_reminder = simpledialog.askstring("Add Reminder", f"Enter reminder for {date_str}:")
            if new_reminder:
                self.reminders[date_str] = new_reminder
                messagebox.showinfo("Reminder Added", f"Reminder set for {date_str}")
        elif action == "view":
            if reminder:
                messagebox.showinfo("Reminder", f"{date_str}: {reminder}")
            else:
                messagebox.showinfo("Reminder", f"No reminder set for {date_str}")
        elif action == "delete":
            if date_str in self.reminders:
                del self.reminders[date_str]
                messagebox.showinfo("Reminder Deleted", f"Reminder deleted for {date_str}")
            else:
                messagebox.showinfo("Reminder", f"No reminder to delete for {date_str}")

if __name__ == "__main__":
    root = tk.Tk()
    app = CalendarApp(root)
    root.mainloop()