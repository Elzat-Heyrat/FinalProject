import tkinter as tk 
from tkinter import ttk 
import secrets 
import string 

def detect_weak_patterns(password):
    normalized = password.lower()
    warnings = []
    
    common_words = ["hello","welcome","password","userscode"]
    for word in common_words:
        if word in normalized:
            warnings.append("Common password word")
            break
        
    for i in range(len(normalized)-2):
        if normalized[i]==normalized[i+1] == normalized[i+2]:
            warnings.append("Repeated characters")
            break
    sequences = [string.digits,string.ascii_lowercase]
    
    for sequence in sequences:
        for i in range(len(sequence)-3):
            part = sequence[i:i+4]
            if part in normalized or part [::-1] in normalized:
                if sequence == string.digits:
                    warnings.append("Sequential numbers")
                else:
                    warnings.append("Sequential letters")
                break
    keyboard_rows = ["qwertyuiop","asdfghjkl","zxcvbnm"]
    found = False
    for row in keyboard_rows:
        for i in range(len(row)-3):
            part = row[i:i+4]
            
            if part in normalized or part[::-1] in normalized:
                found = True
                break
        if found:
            warnings.append("Keyboard pattern")
            break
        found_block = False
        
        for size in range(2,5):
            for i in range(len(normalized)-2*size+1):
                first = normalized[i:i+size]
                second = normalized[i+size:i+2*size]
                if first == second:
                    found_block =True
                    break
            if found_block:
                warnings.append("Repeated letters")
                break
    return warnings
    
def analyze_password(password):
    if not password:
        return "Not entered",0,["Enter a fictional password to begin"]
    length =len(password)
    has_upper =any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_number = any(c.isdigit() for c in password)
    has_symbol = any(not c.isalnum() and not c.isspace() for c in password)
    variety = sum([has_upper,has_lower,has_number,has_symbol])
    
    common_patterns =["password","123456","qwerty","abcdef","admin"]
    normalized = password.lower()
    has_common_pattern = any(p in normalized for p in common_patterns)
    has_repeat = any(normalized[i] == normalized[i+1]==normalized[i+2] 
                    for i in range(len(password)-2))
    
    tips = []
    if length < 15:
        tips.append("Try a longer password or a random passphrase (15+ character)")
    if variety < 3:
        tips.append("For randomly generated passwords,consider a larger character")
    if has_common_pattern:
        tips.append("Avoid common words and predictable sequences")
    if has_repeat:
        tips.append("Avoid long runs of the same character")
        
    if length < 8 or has_common_pattern or has_repeat:
        level,score ="Weak",25
    elif length < 15 or variety < 3:
        level,score ="Moderate",60
    else:
        level,score ="Strong(heuristic)",100
    if not tips:
        tips.append("No basic warning detected.Use a unique password for each account")
    return level,score,tips
def generate_password(length,upper,lower,numbers,symbols):
    groups = []
    if upper:
        groups.append(string.ascii_uppercase)
    if lower:
        groups.append(string.ascii_lowercase)
    if numbers:
        groups.append(string.digits)
    if symbols:
        groups.append(string.punctuation)
    if not groups:
        raise ValueError("Select at least one character category")
    if not isinstance(length,int) or not 8<= length <=64:
        raise ValueError("Choose a length between 8 and 64")
    
    pool ="".join(groups)
    while True:
        candidate ="".join(secrets.choice(pool) for _ in range(length))
        if all (any(c in group for c in candidate) for group in groups):
            return candidate
        
        
def main():
    root = tk.Tk()
    root.title(" Passlab |Password Security Simulator")
    root.geometry("720x560")
    root.minsize(580,520)
    BG = "#0f172a"
    PANEL = "#1e293b"
    TEXT = "#f1f5f9"
    ACCENT = "#38bdf8"
    MUTED = "#94a3b8"
    root.configure(bg=BG)
    style = ttk.Style()
    style.theme_use("clam")
    style.configure(
        "TFrame",
        background=BG
    )
    style.configure(
        "TLabel",
        background=BG,
        foreground=TEXT,
        font=("Segoe UI", 11)
    )
    style.configure(
        "TButton",
        background=ACCENT,
        foreground=BG,
        font=("Segoe UI", 10, "bold"),
        padding=10
    )
    style.map(
        "TButton",
        background=[
            ("pressed", "#0284c7"),
            ("active", "#7dd3fc")
        ]
    )
    style.configure(
        "TEntry",
        fieldbackground=PANEL,
        foreground=TEXT,
        insertcolor=TEXT,
        padding=8
    )
    style.configure(
        "TCheckbutton",
        background=BG,
        foreground=TEXT,
        font=("Segoe UI", 11)
    )
    style.map(
        "TCheckbutton",
        background=[("active", PANEL)]
    )
    style.configure(
        "TNotebook",
        background=BG,
        borderwidth=0
    )
    style.configure(
        "TNotebook.Tab",
        background=PANEL,
        foreground=TEXT,
        padding=(18, 12),
        font=("Segoe UI", 11, "bold")
    )
    style.map(
        "TNotebook.Tab",
        background=[("selected", ACCENT)],
        foreground=[("selected", BG)]
    )
    style.configure(
        "Horizontal.TScale",
        background=BG,
        troughcolor=PANEL
    )
    style.configure(
        "TProgressbar",
        background=ACCENT,
        troughcolor=PANEL,
        thickness=14
    )
    main_frame = ttk.Frame(root,padding=20)
    main_frame.pack(fill="both",expand=True)

    tabs = ttk.Notebook(main_frame)
    ttk.Label(
    main_frame,
    text="PassLab",
    font=("Segoe UI", 32, "bold"),
    foreground=ACCENT).pack(anchor="w")
    ttk.Label(main_frame,text="INTERACTIVE PASSWORD SECURITY SIMULATOR",
    font=("Segoe UI", 10),
    foreground=MUTED).pack(anchor="w", pady=(0, 20))  
    tabs.pack(fill="both",expand=True)
    analyzer = ttk.Frame(tabs,padding=18)
    generator = ttk.Frame(tabs,padding=18)
    tabs.add(analyzer,text="Strength Analyzer")
    tabs.add(generator,text="Password Generator")
    password_var = tk.StringVar()
    show_password = tk.BooleanVar(value=False)
    ttk.Label(analyzer,text="Enter a fictional password(not a real account password):").pack(anchor="w")
    entry = ttk.Entry(analyzer,textvariable=password_var,show="*")
    entry.pack(fill="x",pady=8)
    ttk.Checkbutton(analyzer,text="Show password",variable=show_password,
                    command=lambda:entry.configure(show=""if show_password.get()else"*")).pack(anchor="w")
    rating = ttk.Label(analyzer,text="Not entered",font=("Arial",16,"bold"))
    rating.pack(anchor="w",pady=(15,5))
    meter = ttk.Progressbar(analyzer,maximum=100,mode="determinate",style="TProgressbar")
    meter.pack(fill="x")
    feedback = ttk.Label(analyzer,text="",wraplength=485,justify="left")
    feedback.pack(anchor="w",pady=12)
    ttk.Label(analyzer,text="Educational heuristic only;not a guarantee of security",
            wraplength=485).pack(anchor="w",side="bottom")
    
    def update_analysis(*_):
        level,score,tips = analyze_password(password_var.get())
        rating.configure(text=level,foreground={0:"#64748b",25:"#b91c1c",60:"#a16207",100:"#15803d"}[score])
        meter.configure(value=score)
        feedback.configure(text="\n".join("·"+ tip for tip in tips))
        
    password_var.trace_add("write",update_analysis)
    update_analysis()
    
    length =tk.IntVar(value=16)
    length_label = ttk.Label(generator,text="Length: 16")
    length_label.pack(anchor="w")
    
    def update_length(value):
        chosen = int (float(value)+0.5)
        length.set(chosen)
        length_label.configure(text=f"Length:{chosen}")
        
    ttk.Scale(generator,from_=8,to=64,orient="horizontal",value=16,
            command=update_length).pack(fill="x",pady=(3,12))
    options = [tk.BooleanVar(value=True) for _ in range(4)]
    for label,var in zip(["Uppercase(A-Z)","Lowercase(a-z)","Numbers(0-9)","Symbol(!@#...)"],options):
        ttk.Checkbutton(generator,text=label,variable=var).pack(anchor="w")
    output = tk.StringVar()
    status = ttk.Label(generator,text="",wraplength=485)
    
    def on_generate():
        try:
            result = generate_password(length.get(),*(v.get() for v in options))
        except ValueError as error:
            output.set("")
            status.configure(text=str(error))
        else:
            output.set(result)
            status.configure(text="Password generated locally. You can analyze it in the other tab")
            
    def send_to_analyze():
        if output.get():
            password_var.set(output.get())
            tabs.select(analyzer)
            
    ttk.Button(generator,text="Generate Password",command=on_generate).pack(anchor="w",pady=12)
    ttk.Entry(generator,textvariable=output,state="readonly").pack(fill="x")
    ttk.Button(generator,text="Analyze Generated Password",command=send_to_analyze).pack(anchor="w",pady=8)
    status.pack(anchor="w")
    
    root.mainloop()
if __name__ =="__main__":
    main()