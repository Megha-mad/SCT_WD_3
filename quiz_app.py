import tkinter as tk
from tkinter import messagebox

# ---------------- DATA ---------------- #

quiz_data = {
    "Maths": [
        {"q":"2 + 2 = ?", "options":["3","4","5","6"], "ans":["4"], "type":"single"},
        {"q":"5 x 6 = ?", "options":["11","30","20","25"], "ans":["30"], "type":"single"},
        {"q":"Square root of 16?", "options":["2","4","6","8"], "ans":["4"], "type":"single"},
        {"q":"10 / 2 = ?", "options":["2","3","5","10"], "ans":["5"], "type":"single"},
        {"q":"Select prime numbers", "options":["2","4","5","6"], "ans":["2","5"], "type":"multi"},
        {"q":"12 + 8 = ?", "options":["18","20","22","24"], "ans":["20"], "type":"single"},
        {"q":"9 x 9 = ?", "options":["72","81","90","99"], "ans":["81"], "type":"single"},
        {"q":"Even numbers", "options":["1","2","3","4"], "ans":["2","4"], "type":"multi"},
        {"q":"15 - 5 = ?", "options":["5","8","10","15"], "ans":["10"], "type":"single"},
        {"q":"Multiples of 3", "options":["3","4","6","8"], "ans":["3","6"], "type":"multi"}
    ],
    "General Knowledge": [
        {"q":"Capital of India?", "options":["Delhi","Mumbai","Chennai","Kolkata"], "ans":["Delhi"], "type":"single"},
        {"q":"National Animal of India?", "options":["Tiger","Lion","Elephant","Horse"], "ans":["Tiger"], "type":"single"},
        {"q":"Colors in Indian Flag", "options":["White","Green","Red","Orange"], "ans":["White","Green","Orange"], "type":"multi"},
        {"q":"Father of Nation?", "options":["Nehru","Gandhi","Patel","Bose"], "ans":["Gandhi"], "type":"single"},
        {"q":"Continents", "options":["Asia","Africa","Greenland","Europe"], "ans":["Asia","Africa","Europe"], "type":"multi"},
        {"q":"Largest ocean?", "options":["Atlantic","Indian","Pacific","Arctic"], "ans":["Pacific"], "type":"single"},
        {"q":"National bird?", "options":["Peacock","Crow","Sparrow","Eagle"], "ans":["Peacock"], "type":"single"},
        {"q":"Planets", "options":["Earth","Moon","Mars","Sun"], "ans":["Earth","Mars"], "type":"multi"},
        {"q":"National flower?", "options":["Rose","Lotus","Lily","Tulip"], "ans":["Lotus"], "type":"single"},
        {"q":"Freedom fighters", "options":["Gandhi","Newton","Bose","Einstein"], "ans":["Gandhi","Bose"], "type":"multi"}
    ],
    "Physics": [
        {"q":"Unit of force?", "options":["Joule","Newton","Watt","Volt"], "ans":["Newton"], "type":"single"},
        {"q":"Speed formula?", "options":["d/t","t/d","d×t","t×d"], "ans":["d/t"], "type":"single"},
        {"q":"Energy unit", "options":["Joule","Volt","Ampere","Ohm"], "ans":["Joule"], "type":"single"},
        {"q":"SI units", "options":["Meter","Kg","Sec","Liter"], "ans":["Meter","Kg","Sec"], "type":"multi"},
        {"q":"Gravity on Earth?", "options":["9.8","10","8.9","9"], "ans":["9.8"], "type":"single"},
        {"q":"Light sources", "options":["Sun","Moon","Bulb","Mirror"], "ans":["Sun","Bulb"], "type":"multi"},
        {"q":"Sound unit?", "options":["Decibel","Watt","Joule","Volt"], "ans":["Decibel"], "type":"single"},
        {"q":"Conductors", "options":["Copper","Plastic","Iron","Wood"], "ans":["Copper","Iron"], "type":"multi"},
        {"q":"Velocity unit?", "options":["m/s","km","kg","m"], "ans":["m/s"], "type":"single"},
        {"q":"Motion types", "options":["Linear","Circular","Thermal","Chemical"], "ans":["Linear","Circular"], "type":"multi"}
    ],
    "Chemistry": [
        {"q":"H2O is?", "options":["Oxygen","Hydrogen","Water","Salt"], "ans":["Water"], "type":"single"},
        {"q":"NaCl is?", "options":["Sugar","Salt","Acid","Base"], "ans":["Salt"], "type":"single"},
        {"q":"Acids", "options":["HCl","NaOH","H2SO4","KOH"], "ans":["HCl","H2SO4"], "type":"multi"},
        {"q":"Bases", "options":["NaOH","KOH","HCl","H2SO4"], "ans":["NaOH","KOH"], "type":"multi"},
        {"q":"Gas used in breathing?", "options":["Oxygen","Nitrogen","CO2","Hydrogen"], "ans":["Oxygen"], "type":"single"},
        {"q":"Chemical elements", "options":["Gold","Water","Iron","Air"], "ans":["Gold","Iron"], "type":"multi"},
        {"q":"pH of water?", "options":["5","6","7","8"], "ans":["7"], "type":"single"},
        {"q":"Metals", "options":["Iron","Gold","Plastic","Wood"], "ans":["Iron","Gold"], "type":"multi"},
        {"q":"CO2 is?", "options":["Solid","Liquid","Gas","Plasma"], "ans":["Gas"], "type":"single"},
        {"q":"Non-metals", "options":["Oxygen","Nitrogen","Iron","Gold"], "ans":["Oxygen","Nitrogen"], "type":"multi"}
    ]
}

# ---------------- APP CORE ---------------- #

root = tk.Tk()
root.title("SkillCraft - Full Quiz System")
root.geometry("950x700")
root.configure(bg="#0f1020")

current_user = ""
current_subject = None
q_index = 0
user_answers = {}
subject_scores = {}   # stores score per subject

# ---------------- LOGIN ---------------- #

def show_login():
    clear()
    tk.Label(root, text="SkillCraft Quiz System", font=("Arial",26,"bold"),
             fg="#00ffd5", bg="#0f1020").pack(pady=40)

    tk.Label(root, text="Enter Username", font=("Arial",14),
             fg="white", bg="#0f1020").pack(pady=10)

    global username_entry
    username_entry = tk.Entry(root, font=("Arial",14))
    username_entry.pack(pady=10)

    tk.Button(root, text="Login", font=("Arial",12,"bold"),
              bg="#00ffd5", fg="black", padx=20, pady=10,
              command=login).pack(pady=20)

def login():
    global current_user
    name = username_entry.get().strip()
    if not name:
        messagebox.showerror("Error","Enter username")
        return
    current_user = name
    show_dashboard()

# ---------------- DASHBOARD ---------------- #

def show_dashboard():
    clear()
    tk.Label(root, text=f"Welcome, {current_user}", font=("Arial",22,"bold"),
             fg="#00ffd5", bg="#0f1020").pack(pady=20)

    tk.Label(root, text="Select Subject", font=("Arial",16),
             fg="white", bg="#0f1020").pack(pady=10)

    menu = tk.Frame(root, bg="#0f1020")
    menu.pack(pady=20)

    for sub in quiz_data:
        status = "Attempted" if sub in subject_scores else "Not Attempted"
        tk.Button(menu, text=f"{sub}  ({status})", width=30, height=2,
                  bg="#1a1c3b", fg="white", font=("Arial",12,"bold"),
                  command=lambda s=sub: start_subject(s)).pack(pady=10)

    tk.Button(root, text="Final Submit (All Subjects)",
              bg="#00ffd5", fg="black", font=("Arial",12,"bold"),
              padx=20, pady=10, command=final_result).pack(pady=30)

def clear():
    for w in root.winfo_children():
        w.destroy()

def start_subject(sub):
    global current_subject, q_index, user_answers
    current_subject = sub
    q_index = 0
    user_answers = {}
    show_quiz()

# ---------------- QUIZ ENGINE ---------------- #

def show_quiz():
    clear()

    tk.Label(root, text=f"{current_subject} Quiz", font=("Arial",22,"bold"),
             fg="#00ffd5", bg="#0f1020").pack(pady=15)

    global q_label, option_frame, result_label
    q_label = tk.Label(root, text="", font=("Arial",14),
                       fg="white", bg="#0f1020", wraplength=800)
    q_label.pack(pady=15)

    option_frame = tk.Frame(root, bg="#0f1020")
    option_frame.pack(pady=10)

    result_label = tk.Label(root, text="", font=("Arial",12,"bold"),
                            fg="#00ffd5", bg="#0f1020")
    result_label.pack(pady=10)

    nav = tk.Frame(root, bg="#0f1020")
    nav.pack(pady=20)

    tk.Button(nav, text="Previous", command=prev_q,
              bg="#1a1c3b", fg="white", padx=15, pady=8).pack(side="left", padx=10)

    tk.Button(nav, text="Next", command=next_q,
              bg="#1a1c3b", fg="white", padx=15, pady=8).pack(side="left", padx=10)

    tk.Button(nav, text="Submit Question", command=submit_q,
              bg="#00ffd5", fg="black", padx=20, pady=8).pack(side="left", padx=10)

    load_question()

# ---------------- QUESTION LOAD ---------------- #

def load_question():
    for w in option_frame.winfo_children():
        w.destroy()

    q = quiz_data[current_subject][q_index]
    q_label.config(text=f"Q{q_index+1}. {q['q']}")

    result_label.config(text="")

    # Single Choice
    if q["type"] == "single":
        for opt in q["options"]:
            btn = tk.Label(option_frame, text=opt, font=("Arial",12),
                           fg="white", bg="#0f1020", anchor="w",
                           padx=10, pady=6)
            btn.pack(fill="x", pady=5)

            btn.bind("<Button-1>", lambda e,o=opt,w=btn: select_single(o,w))

            if q_index in user_answers and user_answers[q_index] == [opt]:
                highlight(w=btn)

    # Multi Choice
    else:
        for opt in q["options"]:
            btn = tk.Label(option_frame, text=opt, font=("Arial",12),
                           fg="white", bg="#0f1020", anchor="w",
                           padx=10, pady=6)
            btn.pack(fill="x", pady=5)

            btn.bind("<Button-1>", lambda e,o=opt,w=btn: toggle_multi(o,w))

            if q_index in user_answers and opt in user_answers[q_index]:
                btn.config(bg="#00ffd5", fg="black")

    if q_index in user_answers:
        if set(user_answers[q_index]) == set(q["ans"]):
            result_label.config(text="Correct ✅")
        else:
            result_label.config(text="Wrong ❌")

# ---------------- SELECTION LOGIC ---------------- #

def clear_colors():
    for w in option_frame.winfo_children():
        w.config(bg="#0f1020", fg="white")

def highlight(w):
    clear_colors()
    w.config(bg="#00ffd5", fg="black")

def select_single(opt, widget):
    user_answers[q_index] = [opt]
    highlight(widget)

def toggle_multi(opt, widget):
    if q_index not in user_answers:
        user_answers[q_index] = []

    if opt in user_answers[q_index]:
        user_answers[q_index].remove(opt)
        widget.config(bg="#0f1020", fg="white")
    else:
        user_answers[q_index].append(opt)
        widget.config(bg="#00ffd5", fg="black")

# ---------------- NAVIGATION ---------------- #

def submit_q():
    if q_index not in user_answers:
        messagebox.showwarning("Warning","Select an answer")
        return

    q = quiz_data[current_subject][q_index]
    if set(user_answers[q_index]) == set(q["ans"]):
        result_label.config(text="Correct ✅")
    else:
        result_label.config(text="Wrong ❌")

def next_q():
    global q_index
    if q_index < 9:
        q_index += 1
        load_question()
    else:
        show_subject_result()

def prev_q():
    global q_index
    if q_index > 0:
        q_index -= 1
        load_question()

# ---------------- SUBJECT RESULT ---------------- #

def show_subject_result():
    clear()

    score = 0
    for i,q in enumerate(quiz_data[current_subject]):
        if i in user_answers and set(user_answers[i]) == set(q["ans"]):
            score += 1

    subject_scores[current_subject] = score

    tk.Label(root, text=f"{current_subject} Completed 🎉",
             font=("Arial",24,"bold"), fg="#00ffd5", bg="#0f1020").pack(pady=30)

    tk.Label(root, text=f"Score: {score} / 10",
             font=("Arial",18), fg="white", bg="#0f1020").pack(pady=15)

    btns = tk.Frame(root, bg="#0f1020")
    btns.pack(pady=30)

    tk.Button(btns, text="Back to Dashboard",
              bg="#1a1c3b", fg="white",
              font=("Arial",12,"bold"),
              padx=20, pady=10,
              command=show_dashboard).pack(pady=10)

    tk.Button(btns, text="Attempt Another Subject",
              bg="#00ffd5", fg="black",
              font=("Arial",12,"bold"),
              padx=20, pady=10,
              command=show_dashboard).pack(pady=10)

# ---------------- FINAL RESULT ---------------- #

def final_result():
    clear()

    tk.Label(root, text="Final Result Summary",
             font=("Arial",26,"bold"),
             fg="#00ffd5", bg="#0f1020").pack(pady=30)

    total_score = 0
    total_questions = 0

    for sub,score in subject_scores.items():
        tk.Label(root, text=f"{sub} : {score} / 10",
                 font=("Arial",16),
                 fg="white", bg="#0f1020").pack(pady=5)
        total_score += score
        total_questions += 10

    tk.Label(root, text=f"\nTotal Score: {total_score} / {total_questions}",
             font=("Arial",20,"bold"),
             fg="#00ffd5", bg="#0f1020").pack(pady=20)

    btns = tk.Frame(root, bg="#0f1020")
    btns.pack(pady=30)

    tk.Button(btns, text="Back",
              bg="#1a1c3b", fg="white",
              font=("Arial",12,"bold"),
              padx=20, pady=10,
              command=show_dashboard).pack(pady=10)

    tk.Button(btns, text="Final Submit",
              bg="#00ffd5", fg="black",
              font=("Arial",12,"bold"),
              padx=20, pady=10,
              command=exit_app).pack(pady=10)

# ---------------- EXIT ---------------- #

def exit_app():
    messagebox.showinfo("Submitted","Quiz Submitted Successfully!")
    root.destroy()

# ---------------- START APP ---------------- #

show_login()
root.mainloop()

