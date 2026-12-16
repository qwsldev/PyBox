import customtkinter as ctk
from tkinter import colorchooser
from tkinter import filedialog
import secrets
import string
import qrcode
import webbrowser

ctk.set_appearance_mode("light")
ctk.FontManager.load_font("fonts/Inter-Regular.ttf")
ctk.FontManager.load_font("fonts/Inter-Bold.ttf")
ctk.FontManager.load_font("fonts/JetBrainsMono-Bold.ttf")

app = ctk.CTk()
app.geometry("750x550")
app.resizable(False, False)
app.title("PyBox")
app.configure(fg_color=("#F2F4F8", "#141619"))

app.grid_columnconfigure(1, weight=1)
app.grid_rowconfigure(0, weight=1)

sidebar = ctk.CTkFrame(app, width=190, corner_radius=0, fg_color=("#E5E9F0", "#1a1d23"))
sidebar.grid(row=0, column=0, sticky="nsew")
sidebar.grid_propagate(False)

logo = ctk.CTkLabel(sidebar, text="PyBox", text_color=("#5E84C4", "#779BD4"), font=("Inter", 28, "bold"))
logo.pack(anchor="w", padx=22, pady=(24, 25))

main_area = ctk.CTkFrame(app, corner_radius=14, fg_color=("#FFFFFF", "#1e2228"))
main_area.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

pages = {}
buttons = {}

tools = ["Password Generator", "QR Creator", "Focus Timer", "Settings"]

def switch_page(name):
    for btn_name, btn in buttons.items():
        if btn_name == name:
            btn.configure(fg_color=("#5E84C4", "#779bd4"), text_color=("#FFFFFF", "#141619"), hover_color=("#4A6FA8", "#5e82bd"))
        else:
            btn.configure(fg_color="transparent", text_color=("#64748B", "#a0abc0"), hover_color=("#D8DEE9", "#252A32"))
    for page_name, frame in pages.items():
        if page_name == name:
            frame.pack(fill="both", expand=True, padx=20, pady=20)
        else:
            frame.pack_forget()

for tool in tools:
    frame = ctk.CTkFrame(main_area, fg_color="transparent")
    ctk.CTkLabel(frame, text=tool, text_color=("#1E293B", "#DCE4F2"), font=("Inter", 22, "bold")).pack(anchor="w")
    pages[tool] = frame
    btn = ctk.CTkButton(sidebar, text=tool, font=("Inter", 14, "bold"), height=38, corner_radius=8, anchor="w", command=lambda t=tool: switch_page(t))
    if tool == "Settings":
        btn.pack(side="bottom", fill="x", padx=14, pady=(4, 20))
    else:
        btn.pack(fill="x", padx=14, pady=4)
    buttons[tool] = btn

def page_passgen(frame):
    safe_punct = "!@#$%^&*()-_=+[]{}|;:,.?/"
    def pass_gener(l, numen, symen, symens):
        alphabet = string.ascii_letters
        if numen:
            alphabet += string.digits
        if symen:
            alphabet += string.punctuation
        if symens:
            alphabet += safe_punct

        password = ''.join(secrets.choice(alphabet) for _ in range(int(l)))
        pass_entry.configure(state="normal") 
        pass_entry.delete(0, "end")               
        pass_entry.insert(0, password)        
        pass_entry.configure(state="readonly")

    def update_label(value):
        len_label.configure(text=f"Password Length: {int(value)}")

    def on_symall():
        if sym_chbox.get():
            sym_chboxs.deselect()

    def on_symbase():
        if sym_chboxs.get():
            sym_chbox.deselect()

    def copytext():
        pwd = pass_entry.get()
        if not pwd:
            return
        app.clipboard_clear()
        app.clipboard_append(pwd)
        copy_btn.configure(text="Copied! ✓", fg_color=("#2E8B8B", "#6BB3B2"), hover_color=("#247070", "#5A9E9D"), text_color=("#FFFFFF", "#141619"))
        app.after(1500, lambda: copy_btn.configure(text="Copy ⧉", fg_color=("#5E84C4", "#779BD4"), hover_color=("#4A6FA8", "#5E82BD"), text_color=("#FFFFFF", "#141619")))

    pass_entframe = ctk.CTkFrame(frame, fg_color="transparent", width=350, height=55)
    pass_entframe.pack(anchor="w", pady=(1, 7), padx=5)
    pass_entframe.pack_propagate(False)
    pass_entry = ctk.CTkEntry(pass_entframe, placeholder_text="Password is gonna be here...", fg_color=("#F8FAFC", "#141619"), border_color=("#D8DEE9", "#2E3440"), border_width=1, corner_radius=8, text_color=("#1E293B", "#DCE4F2"), placeholder_text_color=("#94A3B8", "#64748B"), font=("Inter", 13), height=29, width=250)
    pass_entry.pack(pady=(15, 5), side="left")
    pass_entry.configure(state="readonly")
    copy_btn = ctk.CTkButton(pass_entframe, text="Copy ⧉", fg_color=("#5E84C4", "#779BD4"), hover_color=("#4A6FA8", "#5E82BD"), text_color=("#FFFFFF", "#141619"), font=("Inter", 14, "bold"), height=29, width=90, corner_radius=8, anchor="w", command=copytext)
    copy_btn.pack(pady=(15, 5), padx=5, anchor="w", side="right")

    len_label = ctk.CTkLabel(frame, text="Password Length: 12", text_color=("#64748B", "#A0ABC0"), font=("Inter", 16, "bold"))
    len_label.pack(pady=(20, 5), anchor="w")
    len_slider = ctk.CTkSlider(frame, from_=1, to=24, number_of_steps=23, progress_color=("#5E84C4", "#779BD4"), button_color=("#5E84C4", "#779BD4"), button_hover_color=("#4A6FA8", "#5E82BD"), width=225, command=update_label)
    len_slider.pack(anchor="w", pady=(5, 5))
    len_slider.set(12)
    ln_dcframe = ctk.CTkFrame(frame, fg_color="transparent", width=225, height=20)
    ln_dcframe.pack_propagate(False)
    ln_dcframe.pack(anchor="w", pady=(1, 7), padx=5)
    ctk.CTkLabel(ln_dcframe, text="1", text_color=("#64748B", "#A0ABC0"), font=("Inter", 12, "bold")).pack(side="left")
    ctk.CTkLabel(ln_dcframe, text="24", text_color=("#64748B", "#A0ABC0"), font=("Inter", 12, "bold")).pack(side="right")
    num_chvar = ctk.BooleanVar(value=True)
    num_chbox = ctk.CTkCheckBox(frame, text="Enable digits", fg_color=("#5E84C4", "#779BD4"), hover_color=("#4A6FA8", "#5E82BD"), variable=num_chvar, onvalue=True, offvalue=False)
    num_chbox.pack(anchor="w", pady=5)
    sym_chvar = ctk.BooleanVar(value=False)
    sym_chbox = ctk.CTkCheckBox(frame, text="Enable symbols (all)", fg_color=("#5E84C4", "#779BD4"), hover_color=("#4A6FA8", "#5E82BD"), variable=sym_chvar, onvalue=True, offvalue=False, command=on_symall)
    sym_chbox.pack(anchor="w", pady=5)
    sym_chvars = ctk.BooleanVar(value=False)
    sym_chboxs = ctk.CTkCheckBox(frame, text="Enable symbols (basic)", fg_color=("#5E84C4", "#779BD4"), hover_color=("#4A6FA8", "#5E82BD"), variable=sym_chvars, onvalue=True, offvalue=False, command=on_symbase)
    sym_chboxs.pack(anchor="w", pady=5)
    gen_btn = ctk.CTkButton(frame, text="Generate Password", fg_color=("#5E84C4", "#779BD4"), hover_color=("#4A6FA8", "#5E82BD"), text_color=("#FFFFFF", "#141619"), font=("Inter", 14, "bold"), height=38, corner_radius=8, anchor="w", command=lambda: pass_gener(len_slider.get(), num_chvar.get(), sym_chvar.get(), sym_chvars.get()))
    gen_btn.pack(pady=20, padx=5, anchor="w")

def page_qrcreator(frame):
    current_qr = None
    scrframe = ctk.CTkScrollableFrame(frame, fg_color="transparent", scrollbar_button_color=("#D8DEE9", "#2E3440"), scrollbar_button_hover_color=("#5E84C4", "#779BD4"))
    scrframe.pack(fill="both", expand=True, pady=(10, 0))
    selected_color = "#1E293B"
    colormap = {
    "Black": "#1E293B",
    "Blue": "#5E84C4",
    "Teal": "#0D9488",
    "Red": "#BE123C"
    }
    def color_change(choice):
        nonlocal selected_color
        if choice == "Custom...":
            color = colorchooser.askcolor(color=selected_color, title="Choose QR Color")[1]
            if color:
                selected_color = color
                color_seg.configure(selected_color=color, selected_hover_color=color)
        else:
            selected_color = colormap[choice]
            color_seg.configure(selected_color=("#5E84C4", "#779BD4"), selected_hover_color=("#4A6FA8", "#5E82BD"))

    def generate_qr():
        nonlocal current_qr
        text = url_entry.get()
        if not text:
            return
        
        correctmap = {
        "Low (7%)": qrcode.constants.ERROR_CORRECT_L,
        "Medium (15%)": qrcode.constants.ERROR_CORRECT_M,
        "Quartile (25%)": qrcode.constants.ERROR_CORRECT_Q,
        "High (30%)": qrcode.constants.ERROR_CORRECT_H
        }

        qrcorrectr = correctmap.get(correct_com.get(), qrcode.constants.ERROR_CORRECT_M)
        qr = qrcode.QRCode(version=1, error_correction=qrcorrectr, box_size=10, border=int(bd_slider.get()))
        qr.add_data(text)
        qr.make(fit=True)
        img = qr.make_image(fill_color=selected_color, back_color="#FFFFFF").get_image()
        current_qr = img
        qr_ctk = ctk.CTkImage(light_image=img, dark_image=img, size=(180, 180))
        qr_label.configure(image=qr_ctk, text="")

    def save_qr():
        if current_qr is None:
            return

        filepath = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG Image", "*.png")], initialfile="my_qr.png", title="Save QR-Code")
        if filepath:
            current_qr.save(filepath)
            qrsave_btn.configure(text="Saved! ✓", fg_color=("#2E8B8B", "#6BB3B2"), hover_color=("#247070", "#5A9E9D"), text_color=("#FFFFFF", "#141619"))
            app.after(1500, lambda: qrsave_btn.configure(text="Save QR-Code", fg_color=("#5E84C4", "#779BD4"), hover_color=("#4A6FA8", "#5E82BD"), text_color=("#FFFFFF", "#141619")))

    qrimgframe = ctk.CTkFrame(scrframe, fg_color="transparent")
    qrimgframe.pack(anchor="w", pady=(1, 7), padx=5)
    qr_label = ctk.CTkLabel(qrimgframe, text="QR-Code will appear here...")
    qr_label.pack(side="left", padx=(0, 25))
    qrsave_btn = ctk.CTkButton(qrimgframe, text="Save QR-Code", fg_color=("#5E84C4", "#779BD4"), hover_color=("#4A6FA8", "#5E82BD"), text_color=("#FFFFFF", "#141619"), font=("Inter", 14, "bold"), height=30, width=85, corner_radius=8, anchor="w", command=save_qr)
    qrsave_btn.pack(side="right")
    url_entry = ctk.CTkEntry(scrframe, placeholder_text="Enter the URL or words...", fg_color=("#F8FAFC", "#141619"), border_color=("#D8DEE9", "#2E3440"), border_width=1, corner_radius=8, text_color=("#1E293B", "#DCE4F2"), placeholder_text_color=("#94A3B8", "#64748B"), font=("Inter", 13), state="normal", width=275)
    url_entry.pack(pady=(15, 5), anchor="w")
    color_seg = ctk.CTkSegmentedButton(scrframe, values=["Black", "Blue", "Teal", "Red", "Custom..."], fg_color=("#CBD5E1", "#141619"), unselected_color=("#CBD5E1", "#141619"), unselected_hover_color=("#94A3B8", "#252A32"), selected_color=("#5E84C4", "#779BD4"), selected_hover_color=("#4A6FA8", "#5E82BD"), text_color=("#1E293B", "#DCE4F2"), command=color_change)
    color_seg.set("Black")
    color_seg.pack(anchor="w", pady=(15, 7))
    ctk.CTkLabel(scrframe, text="Error Correction", text_color=("#64748B", "#A0ABC0"), font=("Inter", 16, "bold")).pack(pady=(20, 5), anchor="w")
    correct_com = ctk.CTkComboBox(scrframe, values=["Low (7%)", "Medium (15%)", "Quartile (25%)", "High (30%)"], width=225, height=28, corner_radius=8, border_width=1, font=("Inter", 13), dropdown_font=("Inter", 13), fg_color=("#F8FAFC", "#141619"), border_color=("#D8DEE9", "#2E3440"), text_color=("#1E293B", "#DCE4F2"), button_color=("#5E84C4", "#779BD4"), button_hover_color=("#4A6FA8", "#5E82BD"), dropdown_fg_color=("#FFFFFF", "#1E2228"), dropdown_hover_color=("#E5E9F0", "#252A32"), dropdown_text_color=("#1E293B", "#DCE4F2"), state="readonly")
    correct_com.pack(anchor="w", pady=(10, 5))
    correct_com.set("Medium (15%)")
    ctk.CTkLabel(scrframe, text="Border Scale", text_color=("#64748B", "#A0ABC0"), font=("Inter", 16, "bold")).pack(pady=(20, 5), anchor="w")
    bd_slider = ctk.CTkSlider(scrframe, from_=1, to=4, number_of_steps=3, progress_color=("#5E84C4", "#779BD4"), button_color=("#5E84C4", "#779BD4"), button_hover_color=("#4A6FA8", "#5E82BD"), width=200)
    bd_slider.pack(anchor="w", pady=(5, 5))
    bd_slider.set(2)
    bd_dcframe = ctk.CTkFrame(scrframe, fg_color="transparent", width=200, height=20)
    bd_dcframe.pack_propagate(False)
    bd_dcframe.pack(anchor="w", pady=(1, 7), padx=5)
    ctk.CTkLabel(bd_dcframe, text="1", text_color=("#64748B", "#A0ABC0"), font=("Inter", 12, "bold")).pack(side="left")
    ctk.CTkLabel(bd_dcframe, text="4", text_color=("#64748B", "#A0ABC0"), font=("Inter", 12, "bold")).pack(side="right")
    urlg_btn = ctk.CTkButton(scrframe, text="Create QR-code", fg_color=("#5E84C4", "#779BD4"), hover_color=("#4A6FA8", "#5E82BD"), text_color=("#FFFFFF", "#141619"), font=("Inter", 14, "bold"), height=36, corner_radius=8, anchor="w", command=generate_qr)
    urlg_btn.pack(pady=20, padx=15, anchor="w")

def page_focustimer(frame):
    totaltime = 25 * 60
    timeleft = totaltime
    is_running = False
    timer_id = None

    def mode_change(choice):
        nonlocal totaltime, timeleft
        if choice == "Focus (25m)":
            mintime = 25
        elif choice == "Short Break (5m)":
            mintime = 5
        elif choice == "Long Break (15m)":
            mintime = 15
        elif choice == "Custom...":
            timedialog = ctk.CTkInputDialog(text="Enter minutes:", title="Custom Timer")
            userinput = timedialog.get_input()
            if userinput and userinput.isdigit() and int(userinput) > 0 and int(userinput) <= 180:
                mintime = int(userinput)
                mode_seg.set("")
                status_label.configure(text="Custom timer ready", text_color=("#64748B", "#A0ABC0"))
            else:
                mode_seg.set("")
                return

        totaltime = mintime * 60
        timeleft = totaltime
        update_label()
        resettime()

    def resettime():
        nonlocal timeleft, is_running, timer_id
        is_running = False
        if timer_id is not None:
            app.after_cancel(timer_id)
            timer_id = None

        timeleft = totaltime
        update_label()
        time_bar.set(1.0)
        status_label.configure(text="Ready to focus", text_color=("#64748B", "#A0ABC0"))
        start_btn.configure(text="▶", fg_color=("#5E84C4", "#779BD4"), hover_color=("#4A6FA8", "#5E82BD"))

    def ticktime():
        nonlocal timeleft, is_running, timer_id
        if is_running and timeleft > 0:
            timeleft -= 1
            update_label()
            if totaltime > 0:
                time_bar.set(timeleft / totaltime)
            
            timer_id = app.after(1000, ticktime)
        elif timeleft == 0:
            is_running = False
            timer_id = None
            app.bell()
            status_label.configure(text="Time's up! Great job ✓", text_color=("#16A34A", "#4ADE80"))
            start_btn.configure(text="▶", fg_color=("#5E84C4", "#779BD4"), hover_color=("#4A6FA8", "#5E82BD"))

    def update_label():
        hours, rem = divmod(timeleft, 3600)
        mins, secs = divmod(rem, 60)
        if hours > 0:
            time_label.configure(text=f"{hours:02d}:{mins:02d}:{secs:02d}")
            time_label.configure(font=("JetBrains Mono", 54, "bold"))
        else:
            time_label.configure(text=f"{mins:02d}:{secs:02d}")
            time_label.configure(font=("JetBrains Mono", 76, "bold"))

    def toggle_btn():
        nonlocal is_running, timer_id
        if not is_running and timeleft > 0:
            is_running = True
            start_btn.configure(text="II", fg_color=("#D97706", "#EAB308"), hover_color=("#B45309", "#CA8A04"))
            if mode_seg.get() == "Short Break (5m)" or mode_seg.get() == "Long Break (15m)":
                status_label.configure(text="Take a short breather", text_color=("#2E8B8B", "#6BB3B2"))
            else:
                status_label.configure(text="Stay focused on your task", text_color=("#5E84C4", "#779BD4"))
            timer_id = app.after(1000, ticktime)
        else:
            is_running = False
            status_label.configure(text="Timer paused", text_color=("#D97706", "#EAB308"))
            start_btn.configure(text="▶", fg_color=("#5E84C4", "#779BD4"), hover_color=("#4A6FA8", "#5E82BD"))
            if timer_id is not None:
                app.after_cancel(timer_id)
                timer_id = None

    mode_seg = ctk.CTkSegmentedButton(frame, values=["Focus (25m)", "Short Break (5m)", "Long Break (15m)", "Custom..."], fg_color=("#CBD5E1", "#141619"), unselected_color=("#CBD5E1", "#141619"), unselected_hover_color=("#94A3B8", "#252A32"), selected_color=("#5E84C4", "#779BD4"), selected_hover_color=("#4A6FA8", "#5E82BD"), text_color=("#1E293B", "#DCE4F2"), command=mode_change)
    mode_seg.set("Focus (25m)")
    mode_seg.pack(anchor="w", pady=(15, 7), padx=30)
    timelb_frame = ctk.CTkFrame(frame, fg_color="transparent", width=310, height=75)
    timelb_frame.pack_propagate(False)
    timelb_frame.pack(anchor="w", pady=(17, 7), padx=5)
    time_label = ctk.CTkLabel(timelb_frame, text="25:00", text_color=("#1E293B", "#DCE4F2"), font=("JetBrains Mono", 76, "bold"))
    time_label.pack(side="right")
    time_bar = ctk.CTkProgressBar(frame, width=350, height=10, corner_radius=5, fg_color=("#E5E9F0", "#252A32"), progress_color=("#5E84C4", "#779BD4"))
    time_bar.set(1.0)
    time_bar.pack(pady=(15, 20), anchor="w", padx=30)
    btn_frame = ctk.CTkFrame(frame, fg_color="transparent", width=230, height=75)
    btn_frame.pack_propagate(False)
    btn_frame.pack(pady=(15, 5))
    start_btn = ctk.CTkButton(btn_frame, text="▶", width=56, height=56, corner_radius=28, font=("Inter", 22, "bold"), fg_color=("#5E84C4", "#779BD4"), hover_color=("#4A6FA8", "#5E82BD"), text_color=("#FFFFFF", "#141619"), command=toggle_btn)
    start_btn.pack(side="left", padx=(0, 15))
    reset_btn = ctk.CTkButton(btn_frame, text="■", width=46, height=46, corner_radius=23, font=("Inter", 20, "bold"), fg_color=("#E5E9F0", "#252A32"), hover_color=("#D8DEE9", "#2E3440"), text_color=("#1E293B", "#DCE4F2"), command=resettime)
    reset_btn.pack(side="left")
    statetime_frame = ctk.CTkFrame(frame, fg_color="transparent", height=50, width=400)
    statetime_frame.pack_propagate(False)
    statetime_frame.pack(pady=(5, 10), anchor="w")
    status_label = ctk.CTkLabel(statetime_frame, text="Ready to focus", text_color=("#64748B", "#A0ABC0"), font=("Inter", 14, "bold"))
    status_label.pack(side="bottom")

def page_settings(frame):
    def switch_theme():
        if theme_switch.get() == 1:
            ctk.set_appearance_mode("dark")
        else:
            ctk.set_appearance_mode("light")

    theme_switch = ctk.CTkSwitch(frame, text="App Theme (light/dark)", command=switch_theme)
    theme_switch.pack(pady=10, anchor="w")
    about_card = ctk.CTkFrame(frame, fg_color=("#F8FAFC", "#141619"), border_width=1, border_color=("#D8DEE9", "#2E3440"), corner_radius=12)
    about_card.pack(side="bottom", fill="x", pady=(10, 5))
    ctk.CTkLabel(about_card, text="PyBox v1.0", text_color=("#5E84C4", "#779BD4"), font=("Inter", 16, "bold")).pack(anchor="w", padx=18, pady=(14, 2))
    ctk.CTkLabel(about_card, text="All-in-one desktop utility suite • Built with Python & CustomTkinter", text_color=("#64748B", "#A0ABC0"), font=("Inter", 12)).pack(anchor="w", padx=18, pady=(0, 8))
    gth_btn = ctk.CTkButton(about_card, text="GitHub: @qwsldev ↗", fg_color="transparent", hover_color=("#E5E9F0", "#252A32"), text_color=("#1E293B", "#DCE4F2"), height=26, width=145, corner_radius=8, command=lambda: webbrowser.open("https://github.com/qwsldev"))
    gth_btn.pack(anchor="w", padx=14, pady=(0, 12))

page_passgen(pages["Password Generator"])
page_qrcreator(pages["QR Creator"])
page_focustimer(pages["Focus Timer"])
page_settings(pages["Settings"])

switch_page("Password Generator")

app.mainloop()
