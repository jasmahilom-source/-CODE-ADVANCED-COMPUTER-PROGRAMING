import tkinter as tk
from tkinter import messagebox, ttk
import json
import os

FILE_NAME = "students.json"

# 🎨 COLORS
BG_COLOR = "#f4f6f9"
PRIMARY = "#2c3e50"
ACCENT = "#3498db"
BTN_COLOR = "#2980b9"
BTN_TEXT = "#ffffff"


# ================= MAIN APP =================
class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Student Record System")
        self.geometry("1100x600")
        self.configure(bg=BG_COLOR)

        self.students = self.load_data()

        container = tk.Frame(self, bg=BG_COLOR)
        container.pack(fill="both", expand=True)

        self.frames = {}

        for F in (
            LoginPage,
            DashboardPage,
            AddStudentPage,
            ViewStudentPage,
            SearchStudentPage
        ):
            frame = F(container, self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(LoginPage)

    def show_frame(self, page):
        frame = self.frames[page]

        if page == ViewStudentPage:
            frame.update_list()

        if page == SearchStudentPage:
            frame.reset_search()

        frame.tkraise()

    def load_data(self):
        if os.path.exists(FILE_NAME):
            try:
                with open(FILE_NAME, "r") as file:
                    return json.load(file)
            except:
                return []

        return []

    def save_data(self):
        with open(FILE_NAME, "w") as file:
            json.dump(self.students, file, indent=4)


# ================= LOGIN =================
class LoginPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_COLOR)

        # ===== CENTER FRAME =====
        center_frame = tk.Frame(self, bg=BG_COLOR)
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        # ===== USERNAME =====
        username_frame = tk.Frame(center_frame, bg=BG_COLOR)
        username_frame.pack(pady=10)

        tk.Label(
            username_frame,
            text="👤",
            font=("Arial", 18),
            bg=BG_COLOR
        ).pack(side="left", padx=5)

        self.username = tk.Entry(
            username_frame,
            width=35,
            font=("Arial", 12)
        )
        self.username.pack(side="left", ipady=5)

        # ===== PASSWORD =====
        password_frame = tk.Frame(center_frame, bg=BG_COLOR)
        password_frame.pack(pady=10)

        tk.Label(
            password_frame,
            text="🔒",
            font=("Arial", 18),
            bg=BG_COLOR
        ).pack(side="left", padx=5)

        self.password = tk.Entry(
            password_frame,
            width=35,
            font=("Arial", 12),
            show="*"
        )
        self.password.pack(side="left", ipady=5)

        # ===== LOGIN BUTTON =====
        tk.Button(
            center_frame,
            text="LOGIN",
            width=20,
            font=("Arial", 11, "bold"),
            bg=BTN_COLOR,
            fg=BTN_TEXT,
            activebackground=ACCENT,
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=lambda: controller.show_frame(DashboardPage)
        ).pack(pady=20)


# ================= DASHBOARD =================
class DashboardPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_COLOR)

        tk.Label(
            self,
            text="DASHBOARD",
            font=("Arial", 20, "bold"),
            bg=BG_COLOR,
            fg=PRIMARY
        ).pack(pady=25)

        tk.Button(
            self,
            text="Add Student",
            width=30,
            bg=ACCENT,
            fg="white",
            font=("Arial", 11, "bold"),
            command=lambda: controller.show_frame(AddStudentPage)
        ).pack(pady=8)

        tk.Button(
            self,
            text="View Students",
            width=30,
            bg=ACCENT,
            fg="white",
            font=("Arial", 11, "bold"),
            command=lambda: controller.show_frame(ViewStudentPage)
        ).pack(pady=8)

        tk.Button(
            self,
            text="Search Student",
            width=30,
            bg=ACCENT,
            fg="white",
            font=("Arial", 11, "bold"),
            command=lambda: controller.show_frame(SearchStudentPage)
        ).pack(pady=8)

        tk.Button(
            self,
            text="Logout",
            width=20,
            bg="#e74c3c",
            fg="white",
            font=("Arial", 11, "bold"),
            command=lambda: controller.show_frame(LoginPage)
        ).pack(pady=25)


# ================= ADD STUDENT =================
class AddStudentPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_COLOR)

        self.controller = controller
        self.subjects = []

        tk.Label(
            self,
            text="ADD STUDENT",
            font=("Arial", 18, "bold"),
            bg=BG_COLOR,
            fg=PRIMARY
        ).pack(pady=10)

        self.name = tk.Entry(self, width=40)
        self.sid = tk.Entry(self, width=40)
        self.course = tk.Entry(self, width=40)
        self.subj = tk.Entry(self, width=40)
        self.grade = tk.Entry(self, width=40)

        tk.Label(self, text="Full Name", bg=BG_COLOR).pack()
        self.name.pack(pady=3)

        tk.Label(self, text="Student ID", bg=BG_COLOR).pack()
        self.sid.pack(pady=3)

        tk.Label(self, text="Course", bg=BG_COLOR).pack()
        self.course.pack(pady=3)

        tk.Label(self, text="Subject", bg=BG_COLOR).pack()
        self.subj.pack(pady=3)

        tk.Label(self, text="Grade", bg=BG_COLOR).pack()
        self.grade.pack(pady=3)

        tk.Button(
            self,
            text="ADD SUBJECT",
            bg=ACCENT,
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.add_subject
        ).pack(pady=5)

        self.listbox = tk.Listbox(self, width=60)
        self.listbox.pack(pady=5)

        tk.Button(
            self,
            text="SAVE STUDENT",
            bg=BTN_COLOR,
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.save_student
        ).pack(pady=10)

        tk.Button(
            self,
            text="BACK",
            bg="#7f8c8d",
            fg="white",
            font=("Arial", 10, "bold"),
            command=lambda: controller.show_frame(DashboardPage)
        ).pack()

    def add_subject(self):
        subject = self.subj.get().strip()
        grade = self.grade.get().strip()

        if not subject or not grade:
            messagebox.showwarning("Error", "Enter subject and grade")
            return

        try:
            grade = float(grade)
        except:
            messagebox.showerror("Error", "Grade must be a number")
            return

        self.subjects.append({
            "subject": subject,
            "grade": grade
        })

        self.listbox.insert(
            tk.END,
            f"{subject} - {grade}"
        )

        self.subj.delete(0, tk.END)
        self.grade.delete(0, tk.END)

    def save_student(self):
        if not self.name.get() or not self.sid.get():
            messagebox.showwarning(
                "Error",
                "Fill required fields"
            )
            return

        student = {
            "name": self.name.get(),
            "id": self.sid.get(),
            "course": self.course.get(),
            "subjects": self.subjects
        }

        self.controller.students.append(student)
        self.controller.save_data()

        messagebox.showinfo(
            "Success",
            "Student Added!"
        )

        self.name.delete(0, tk.END)
        self.sid.delete(0, tk.END)
        self.course.delete(0, tk.END)

        self.listbox.delete(0, tk.END)

        self.subjects = []

        self.controller.show_frame(ViewStudentPage)


# ================= VIEW STUDENT =================
class ViewStudentPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_COLOR)

        self.controller = controller

        tk.Label(
            self,
            text="STUDENT RECORDS",
            font=("Arial", 18, "bold"),
            bg=BG_COLOR,
            fg=PRIMARY
        ).pack(pady=10)

        frame = tk.Frame(self, bg=BG_COLOR)
        frame.pack(fill="both", expand=True)

        columns = (
            "ID",
            "Name",
            "Course",
            "Subjects",
            "Grades",
            "Remarks"
        )

        self.tree = ttk.Treeview(
            frame,
            columns=columns,
            show="headings"
        )

        self.setup_columns()

        # Scrollbars
        yscroll = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=self.tree.yview
        )

        xscroll = ttk.Scrollbar(
            frame,
            orient="horizontal",
            command=self.tree.xview
        )

        self.tree.configure(
            yscrollcommand=yscroll.set,
            xscrollcommand=xscroll.set
        )

        self.tree.pack(fill="both", expand=True, side="left")
        yscroll.pack(side="right", fill="y")
        xscroll.pack(side="bottom", fill="x")

        tk.Button(
            self,
            text="DELETE SELECTED",
            bg="#e74c3c",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.delete_student
        ).pack(pady=10)

        tk.Button(
            self,
            text="BACK",
            bg="#7f8c8d",
            fg="white",
            font=("Arial", 10, "bold"),
            command=lambda: controller.show_frame(DashboardPage)
        ).pack()

    def setup_columns(self):

        self.tree.heading("ID", text="ID")
        self.tree.column("ID", width=100, anchor="center")

        self.tree.heading("Name", text="Name")
        self.tree.column("Name", width=180)

        self.tree.heading("Course", text="Course")
        self.tree.column("Course", width=150)

        self.tree.heading("Subjects", text="Subjects")
        self.tree.column("Subjects", width=280)

        self.tree.heading("Grades", text="Grades")
        self.tree.column("Grades", width=150)

        # ✅ FIXED REMARKS COLUMN
        self.tree.heading("Remarks", text="Remarks")
        self.tree.column(
            "Remarks",
            width=120,
            anchor="center"
        )

    def update_list(self):

        for row in self.tree.get_children():
            self.tree.delete(row)

        for student in self.controller.students:

            subjects = student.get("subjects", [])

            subjects_text = ", ".join(
                [s["subject"] for s in subjects]
            )

            grades = [s["grade"] for s in subjects]

            grades_text = ", ".join(
                [str(g) for g in grades]
            )

            avg = (
                round(sum(grades) / len(grades), 2)
                if grades else 0
            )

            remarks = "PASS" if avg >= 75 else "FAIL"

            self.tree.insert(
                "",
                "end",
                values=(
                    student.get("id", ""),
                    student.get("name", ""),
                    student.get("course", ""),
                    subjects_text,
                    grades_text,
                    remarks
                )
            )

    def delete_student(self):

        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "Error",
                "Select a student first"
            )
            return

        data = self.tree.item(selected[0], "values")
        sid = data[0]

        self.controller.students = [
            s for s in self.controller.students
            if s.get("id") != sid
        ]

        self.controller.save_data()
        self.update_list()


# ================= SEARCH STUDENT =================
class SearchStudentPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_COLOR)

        self.controller = controller

        tk.Label(
            self,
            text="SEARCH STUDENT",
            font=("Arial", 16, "bold"),
            bg=BG_COLOR,
            fg=PRIMARY
        ).pack(pady=10)

        self.search_entry = tk.Entry(
            self,
            width=40,
            font=("Arial", 11)
        )

        self.search_entry.pack(pady=5)

        tk.Button(
            self,
            text="SEARCH",
            bg=ACCENT,
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.search
        ).pack(pady=5)

        frame = tk.Frame(self)
        frame.pack(fill="both", expand=True)

        columns = (
            "ID",
            "Name",
            "Course",
            "Subjects",
            "Grades",
            "Remarks"
        )

        self.tree = ttk.Treeview(
            frame,
            columns=columns,
            show="headings"
        )

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)

        self.tree.pack(fill="both", expand=True)

        tk.Button(
            self,
            text="BACK",
            bg="#7f8c8d",
            fg="white",
            font=("Arial", 10, "bold"),
            command=lambda: controller.show_frame(DashboardPage)
        ).pack(pady=10)

    def reset_search(self):

        self.search_entry.delete(0, tk.END)

        for row in self.tree.get_children():
            self.tree.delete(row)

    def search(self):

        query = self.search_entry.get().lower()

        for row in self.tree.get_children():
            self.tree.delete(row)

        for student in self.controller.students:

            if (
                query in student.get("name", "").lower()
                or query in student.get("id", "").lower()
            ):

                subjects = student.get("subjects", [])

                subjects_text = ", ".join(
                    [s["subject"] for s in subjects]
                )

                grades = [s["grade"] for s in subjects]

                grades_text = ", ".join(
                    [str(g) for g in grades]
                )

                avg = (
                    round(sum(grades) / len(grades), 2)
                    if grades else 0
                )

                remarks = "PASS" if avg >= 75 else "FAIL"

                self.tree.insert(
                    "",
                    "end",
                    values=(
                        student.get("id", ""),
                        student.get("name", ""),
                        student.get("course", ""),
                        subjects_text,
                        grades_text,
                        remarks
                    )
                )


# ================= RUN =================
if __name__ == "__main__":
    app = App()
    app.mainloop()