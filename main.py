import customtkinter as ctk
import pandas as pd
import joblib
import os
from datetime import datetime
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Load trained model
model_path = os.path.join(
    os.path.dirname(__file__),
    "student_model.pkl"
)

model = joblib.load(model_path)

# =========================
# 1. WINDOW SETTINGS
# =========================

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Student Success Prediction")
app.geometry("1400x850")
app.minsize(1100, 760)

app.configure(fg_color="#F3F6FC")

# Main layout
app.grid_columnconfigure(1, weight=1)
app.grid_rowconfigure(0, weight=1)

# =========================
# 2. SIDEBAR
# =========================

sidebar = ctk.CTkFrame(
    app,
    width=230,
    corner_radius=0,
    fg_color="#10264D"
)
sidebar.grid(row=0, column=0, sticky="nsew")
sidebar.grid_propagate(False)

logo = ctk.CTkLabel(
    sidebar,
    text="🎓",
    font=("Arial", 44)
)
logo.pack(pady=(22, 0))

app_name = ctk.CTkLabel(
    sidebar,
    text="Student Success\nPrediction",
    font=("Arial", 23, "bold"),
    text_color="white"
)
app_name.pack(pady=6)

description = ctk.CTkLabel(
    sidebar,
    text="Predict • Analyze • Improve",
    font=("Arial", 12),
    text_color="#C5D4EA"
)
description.pack(pady=(0, 16))

menu_items = [
    ("⌂   Home", "home"),
    ("＋   Add Student", "form"),
    ("▥   Prediction", "form"),
    ("🔮   What if?", "whatif"),
    ("🎯   Goal mode", "goal"),
    ("🗓   Study plan", "plan"),
    ("📊   Factors", "factors"),
    ("◷   Analysis", "analysis"),
    ("📈   Progress", "progress"),
    ("✦   Recommendations", "reco"),
    ("▤   Students History", "history"),
]

menu_buttons = []

for text, page in menu_items:
    button = ctk.CTkButton(
        sidebar,
        text=text,
        height=42,
        fg_color="transparent",
        hover_color="#294879",
        text_color="white",
        font=("Arial", 14),
        anchor="w",
        command=lambda p=page: show_page(p)
    )
    button.pack(fill="x", padx=12, pady=3)
    menu_buttons.append((page, button))


# =========================
# 3. MAIN CONTENT
# =========================

main = ctk.CTkFrame(
    app,
    fg_color="#F3F6FC",
    corner_radius=0
)
main.grid(row=0, column=1, sticky="nsew", padx=20, pady=15)

main.grid_columnconfigure((0, 1), weight=1)
main.grid_rowconfigure(2, weight=1)

heading = ctk.CTkLabel(
    main,
    text="Student Success Prediction",
    font=("Arial", 30, "bold"),
    text_color="#10264D"
)
heading.grid(row=0, column=0, columnspan=2,
             sticky="w", pady=(10, 5))

subtitle = ctk.CTkLabel(
    main,
    text="Discover the potential. Build a successful future.",
    font=("Arial", 14),
    text_color="#64748B"
)
subtitle.grid(row=1, column=0, columnspan=2,
              sticky="w", pady=(0, 20))

# =========================
# 4. STUDENT INFORMATION
# =========================

form = ctk.CTkFrame(
    main,
    fg_color="white",
    corner_radius=15
)
form.grid(row=2, column=0, sticky="nsew", padx=(0, 10), pady=5)

form.grid_columnconfigure(0, weight=1)
form.grid_rowconfigure(2, weight=1)   # the fields area takes the free space

form_title = ctk.CTkLabel(
    form,
    text="👤  Add New Student",
    font=("Arial", 21, "bold"),
    text_color="#10264D"
)
form_title.grid(row=0, column=0,
                sticky="w", padx=20, pady=(20, 5))

form_subtitle = ctk.CTkLabel(
    form,
    text="Enter the student information below:",
    font=("Arial", 12),
    text_color="#64748B"
)
form_subtitle.grid(row=1, column=0,
                   sticky="w", padx=20, pady=(0, 10))

# Scrollable area that contains all the fields
fields_frame = ctk.CTkScrollableFrame(
    form,
    fg_color="transparent"
)
fields_frame.grid(row=2, column=0, sticky="nsew", padx=10, pady=0)
fields_frame.grid_columnconfigure((0, 1), weight=1)

# Options for the dropdown lists
LEVEL_5 = ["1 - Very low", "2 - Low", "3 - Medium", "4 - High", "5 - Very high"]
YES_NO = ["Yes", "No"]

# (key, label shown, type, options)
# type: "entry" = free number | "combo" = dropdown list
fields = [
    ("Absences",   "Absences (number)",                 "entry", None),
    ("Studytime",  "Weekly Study Time",                 "combo",
     ["1 - Less than 2 h", "2 - 2 to 5 h", "3 - 5 to 10 h", "4 - More than 10 h"]),
    ("Failures",   "Past Failures",                     "combo", ["0", "1", "2", "3"]),
    ("G1",         "G1 (first period grade /20)",       "entry", None),
    ("G2",         "G2 (second period grade /20)",      "entry", None),
    ("Traveltime", "Travel Time to School",             "combo",
     ["1 - Less than 15 min", "2 - 15 to 30 min", "3 - 30 min to 1 h", "4 - More than 1 h"]),
    ("Freetime",   "Free Time after School",            "combo", LEVEL_5),
    ("Goout",      "Going Out with Friends",            "combo", LEVEL_5),
    ("Higher",     "Wants Higher Education",            "combo", YES_NO),
    ("Internet",   "Internet Access","combo", YES_NO),
    ("Dalc",       "Alcohol on School Days",            "combo", LEVEL_5),
    ("Student",    "Student name or ID (optional)",     "entry", None),
]

entries = {}

for i, (name, text, kind, options) in enumerate(fields):
    row = (i // 2) * 2
    col = i % 2

    label = ctk.CTkLabel(
        fields_frame,
        text=text,
        font=("Arial", 13, "bold"),
        text_color="#334155"
    )
    label.grid(row=row, column=col,
               sticky="w", padx=15, pady=(10, 3))

    if kind == "combo":
        entry = ctk.CTkComboBox(
            fields_frame,
            values=options,
            height=38,
            state="readonly"
        )
        entry.set("Select")
    else:
        entry = ctk.CTkEntry(
            fields_frame,
            placeholder_text="Enter " + name,
            height=38
        )

    entry.grid(row=row + 1, column=col,
               sticky="ew", padx=15, pady=(0, 5))
    entries[name] = entry


# =========================
# 4.1 HELPERS
# =========================

def get_number(name):
    """Read a number from an entry or from a dropdown like '3 - Medium'."""
    return float(entries[name].get().split(" ")[0])


def get_yes_no(name):
    """Read a Yes/No dropdown and return True/False."""
    value = entries[name].get()
    if value not in ("Yes", "No"):
        raise ValueError("Select Yes or No")
    return value == "Yes"


def get_level(prediction):
    """Return (English label, Arabic label, color) for a predicted grade."""
    if prediction < 10:
        return "Weak", "ضعيف", "#B91C1C"
    elif prediction < 12:
        return "Average", "متوسط", "#B45309"
    elif prediction < 14:
        return "Good", "جيد", "#4D7C0F"
    elif prediction < 16:
        return "Very Good", "جيد جداً", "#15803D"
    else:
        return "Excellent", "ممتاز", "#047857"


MAX_ABSENCES = 100   # change this number to limit the absences


class InputError(ValueError):
    """Raised when a value is outside the allowed range."""


def predict_student():
    global last_values, last_prediction
    try:
        # Get student information (the 5 inputs used by the model)
        absences = get_number("Absences")
        studytime = get_number("Studytime")
        failures = get_number("Failures")
        g1 = get_number("G1")
        g2 = get_number("G2")

        # Validate the values
        if not (0 <= g1 <= 20 and 0 <= g2 <= 20):
            raise InputError("G1 and G2 must be between 0 and 20")
        if not 0 <= absences <= MAX_ABSENCES:
            raise InputError(
                f"Error: absences cannot exceed {MAX_ABSENCES} (0 to {MAX_ABSENCES} only)")

        # Extra information (used ONLY for the recommendations)
        traveltime = get_number("Traveltime")
        freetime = get_number("Freetime")
        goout = get_number("Goout")
        higher = get_yes_no("Higher")
        internet = get_yes_no("Internet")   # True / False
        dalc = get_number("Dalc")

        # Prepare input data (same columns as the trained model, without internet)
        values = {
            "absences": absences,
            "studytime": studytime,
            "failures": failures,
            "g1": g1,
            "g2": g2,
            "traveltime": traveltime,
            "freetime": freetime,
            "goout": goout,
            "higher": int(higher),
            "internet": int(internet),
            "dalc": dalc
        }
        # Build the row with the EXACT column names/order used by the model
        student_data = pd.DataFrame(
            [{col: values[col.lower()] for col in model.feature_names_in_}]
        )

        # Make prediction (kept between 0 and 20)
        prediction = model.predict(student_data)[0]
        prediction = max(0, min(20, prediction))
        last_values = dict(values)
        last_prediction = prediction

        # Level (Weak / Average / Good / Very Good / Excellent)
        level_en, level_ar, level_color = get_level(prediction)

        # Display result
        grade_value.configure(
            text=f"{prediction:.2f} / 20",
            text_color=level_color
        )
        grade_bar.set(prediction / 20)
        grade_bar.configure(progress_color=level_color)

        status_label.configure(
            text=f"Result: {level_en} | {level_ar}",
            text_color=level_color
        )

        # =========================
        # Personalized Recommendations
        # =========================
        advice = []

        # --- 1. الغيابات ---
        if absences >= 15:
            advice.append("• Your absences are very high, this strongly hurts your results. Attend classes regularly.\n"
                          "  غياباتك كثيرة جداً وتؤثر بشدة على نتائجك، احرص على الحضور بانتظام.")
        elif absences >= 10:
            advice.append("• Reduce absences and attend classes regularly.\n"
                          "  قلل الغيابات واحرص على حضور الدروس بانتظام.")
        elif absences >= 5:
            advice.append("• Try to reduce your absences.\n"
                          "  حاول تقليل الغيابات.")
        elif absences > 0:
            advice.append("• Very few absences, keep it up.\n"
                          "  غياباتك قليلة جداً، واصل على هذا النهج.")
        else:
            advice.append("• Perfect attendance, well done!\n"
                          "  حضور ممتاز بدون غياب، أحسنت!")

        # --- 2. وقت المراجعة ---
        if studytime <= 1:
            advice.append("• Your study time is very low. Set a daily revision schedule.\n"
                          "  وقت مراجعتك قليل جداً، ضع برنامجاً يومياً للمراجعة.")
        elif studytime <= 2:
            advice.append("• Increase your study time.\n"
                          "  حاول زيادة وقت المراجعة.")
        elif studytime == 3:
            advice.append("• Good study time, try to stay consistent.\n"
                          "  وقت مراجعة جيد، حافظ على الانتظام.")
        else:
            advice.append("• Excellent study habits, keep them.\n"
                          "  عادات مراجعة ممتازة، حافظ عليها.")

        # --- 3. الرسوب السابق (حسب عدد الرسوبات والمعدل) ---
        if failures >= 3:
            advice.append("• Many past failures. Ask your teachers and classmates for regular help.\n"
                          "  لديك رسوبات كثيرة سابقة، اطلب مساعدة الأساتذة والزملاء بانتظام.")
        elif failures == 2:
            advice.append("• You have several past failures, seek extra support in difficult subjects.\n"
                          "  لديك عدة رسوبات سابقة، اطلب دعماً إضافياً في المواد الصعبة.")
        elif failures == 1:
            advice.append("• Focus on difficult subjects.\n"
                          "  ركز على المواد الصعبة.")
        elif prediction < 10:
            advice.append("• No past failures, but your level is low. Work harder to avoid failing.\n"
                          "  ليس لديك رسوب سابق لكن مستواك ضعيف، اجتهد أكثر لتفادي الرسوب.")
        else:
            advice.append("• No past failures, continue your academic progress.\n"
                          "  لا توجد رسوبات سابقة، واصل التقدم في مستواك الدراسي.")

        # --- 4. تطور G1 إلى G2 ---
        diff = g2 - g1
        if diff <= -3:
            advice.append("• Big drop from G1 to G2. Find out what went wrong and fix it quickly.\n"
                          "  انخفاض كبير من G1 إلى G2، اكتشف السبب وعالجه بسرعة.")
        elif diff < 0:
            advice.append("• Your grade dropped from G1 to G2, improve your performance.\n"
                          "  نتيجتك انخفضت من G1 إلى G2، حاول تحسين أدائك.")
        elif diff == 0:
            advice.append("• Your grades are stable, keep working to improve them.\n"
                          "  نتائجك مستقرة، واصل العمل لتحسينها.")
        elif diff < 3:
            advice.append("• Great improvement! Keep it up.\n"
                          "  تحسن رائع! واصل بهذا المستوى.")
        else:
            advice.append("• Outstanding improvement from G1 to G2!\n"
                          "  تحسن مذهل من G1 إلى G2!")

        # --- 5. آخر نقطة G2 ---
        if g2 < 10:
            advice.append("• Your last grade (G2) is below 10. Revise the basics of each subject.\n"
                          "  آخر نقطة لك (G2) أقل من 10، راجع أساسيات كل مادة.")
        elif g2 >= 15:
            advice.append("• Your last grade (G2) is very high, keep this rhythm.\n"
                          "  آخر نقطة لك (G2) مرتفعة، حافظ على هذا الإيقاع.")

        # --- 6. وقت الطريق (Traveltime) ---
        if traveltime >= 4:
            advice.append("• Your trip to school is very long. Use it to review lessons (summaries, audio) and sleep early.\n"
                          "  طريقك إلى المدرسة طويل جداً، استغله في مراجعة الدروس (ملخصات، تسجيلات) ونم مبكراً.")
        elif traveltime == 3:
            advice.append("• Long trip to school. Try to use the travel time to revise a little.\n"
                          "  الطريق إلى المدرسة طويل، حاول استغلال وقته في مراجعة بسيطة.")

        # --- 7. وقت الفراغ (Freetime) ---
        if freetime >= 4 and studytime <= 2:
            advice.append("• You have a lot of free time but you study little. Use part of it for revision.\n"
                          "  لديك وقت فراغ كبير لكنك تراجع قليلاً، خصص جزءاً منه للمراجعة.")
        elif freetime <= 2 and studytime <= 2:
            advice.append("• Your free time is limited. Plan your day to keep at least one daily revision slot.\n"
                          "  وقت فراغك محدود، نظم يومك لتحتفظ بحصة مراجعة يومية على الأقل.")

        # --- 8. الخروج مع الأصدقاء (Goout) ---
        if goout >= 5:
            advice.append("• You go out very often. Balance your social life and your study time.\n"
                          "  تخرج مع أصدقائك كثيراً جداً، وازن بين حياتك الاجتماعية ودراستك.")
        elif goout == 4:
            advice.append("• You go out quite often. Make sure revision comes first.\n"
                          "  تخرج كثيراً نسبياً، احرص أن تكون المراجعة أولاً.")

        # --- 9. الدراسة العليا (Higher) ---
        if not higher:
            advice.append("• Set a clear academic goal (university, training). A goal boosts motivation.\n"
                          "  ضع هدفاً دراسياً واضحاً (جامعة، تكوين)، فالهدف يزيد الدافعية.")
        elif prediction < 12:
            advice.append("• You aim for higher education, so you need to raise your grades.\n"
                          "  تطمح لمواصلة الدراسة العليا، لذا عليك رفع نقاطك.")

        # --- 10. الإنترنت (Internet) ---
        if internet:
            advice.append("• You have internet access. Use it for learning (videos, exercises) and limit distractions during revision.\n"
                          "  لديك إنترنت، استعمله في التعلم (فيديوهات، تمارين) وتجنب المشتتات وقت المراجعة.")
            if studytime <= 2:
                advice.append("• With internet access and little study time, set fixed revision hours away from social media.\n"
                              "  مع توفر الإنترنت وقلة المراجعة، حدد ساعات مراجعة ثابتة بعيداً عن مواقع التواصل.")
        else:
            advice.append("• No internet access. Use the library, books and classmates to get extra resources.\n"
                          "  لا يوجد إنترنت، استعمل المكتبة والكتب وزملاءك للحصول على مراجع إضافية.")

        # --- 11. الكحول في أيام الدراسة (Dalc) ---
        if dalc >= 3:
            advice.append("• Alcohol on school days harms concentration and memory. Avoid it.\n"
                          "  الكحول في أيام الدراسة يضر بالتركيز والذاكرة، تجنبه.")

        # --- 12. نصائح مركبة (عدة عوامل مع بعض) ---
        if absences >= 10 and studytime <= 2:
            advice.append("• High absences with low study time is a risky combination. Fix at least one of them now.\n"
                          "  الغيابات الكثيرة مع قلة المراجعة مزيج خطير، عالج واحداً منهما على الأقل الآن.")

        if failures >= 1 and diff < 0:
            advice.append("• Past failures and a falling grade: ask for help before the next exam.\n"
                          "  رسوب سابق مع تراجع في النقطة: اطلب المساعدة قبل الامتحان القادم.")

        if prediction >= 14 and studytime <= 2:
            advice.append("• Good results with little study time. More revision could take you to excellent.\n"
                          "  نتائج جيدة مع وقت مراجعة قليل، المزيد من المراجعة قد يوصلك للامتياز.")

        if goout >= 4 and freetime >= 4 and studytime <= 2:
            advice.append("• A lot of free time and outings with little study: schedule your revision hours first, then your outings.\n"
                          "  وقت فراغ كثير وخروج كثير مع مراجعة قليلة: حدد ساعات المراجعة أولاً ثم الخروج.")

        # --- 13. نصيحة المعدل المتوقع (5 مستويات) ---
        if prediction < 10:
            advice.append("• Weak level: you need additional academic support.\n"
                          "  مستوى ضعيف: تحتاج إلى دعم دراسي إضافي.")
        elif prediction < 12:
            advice.append("• Average level: aim higher with regular revision.\n"
                          "  مستوى متوسط: اجتهد أكثر بمراجعة منتظمة.")
        elif prediction < 14:
            advice.append("• Good level, but you can still improve.\n"
                          "  مستوى جيد، لكن يمكنك التحسن أكثر.")
        elif prediction < 16:
            advice.append("• Very good level, keep it up.\n"
                          "  مستوى جيد جداً، واصل على هذا المستوى.")
        else:
            advice.append("• Excellent level, maintain it.\n"
                          "  مستوى ممتاز، حافظ عليه.")

        # Show all the advice in the scrollable textbox
        recommendations_text.configure(state="normal")
        recommendations_text.delete("1.0", "end")
        recommendations_text.insert("1.0", "\n\n".join(advice))
        recommendations_text.configure(state="disabled")

        student_name = entries["Student"].get().strip() or "Student"
        history.append((len(history) + 1, g1, g2, prediction, level_en))
        history_rows.append({
            "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "student": student_name, **values,
            "predicted_g3": round(float(prediction), 2), "level": level_en})
        try:
            save_history_row(values, prediction, level_en, student_name)
        except Exception:
            pass   # saving must never break the prediction
        set_text(reco_box, "\n\n".join(advice))

    except InputError as e:
        status_label.configure(text=str(e), text_color="#B91C1C")

    except ValueError:
        status_label.configure(
            text="Please fill all fields correctly!",
            text_color="#B91C1C"
        )

    except KeyError as e:
        status_label.configure(
            text=f"Missing input field: {e}",
            text_color="#B91C1C"
        )

    except Exception as e:
        status_label.configure(
            text=f"Error: {e}",
            text_color="#B91C1C"
        )


# Predict button (always visible under the scrollable fields)
predict_button = ctk.CTkButton(
    form,
    text="✦  Predict Student Success",
    height=48,
    font=("Arial", 16, "bold"),
    corner_radius=10,
    command=predict_student
)
predict_button.grid(
    row=3, column=0,
    padx=20, pady=(20, 8), sticky="ew"
)


def clear_form():
    for widget in entries.values():
        if isinstance(widget, ctk.CTkEntry):
            widget.delete(0, "end")
        else:
            widget.set("Select")
    grade_value.configure(text="-- / 20", text_color="#4DA06C")
    grade_bar.set(0)
    status_label.configure(text="Result: Waiting for prediction",
                           text_color="#14532D")
    recommendations_text.configure(state="normal")
    recommendations_text.delete("1.0", "end")
    recommendations_text.insert("1.0", "Personalized advice will appear here.")
    recommendations_text.configure(state="disabled")


clear_button = ctk.CTkButton(
    form,
    text="↺  Clear form",
    height=38,
    fg_color="transparent",
    border_width=1,
    text_color="#334155",
    hover_color="#E2E8F0",
    command=clear_form
)
clear_button.grid(row=4, column=0, padx=20, pady=(0, 15), sticky="ew")

# =========================
# 5. RESULTS SECTION
# =========================

right = ctk.CTkFrame(
    main,
    fg_color="#F3F6FC",
    corner_radius=0
)
right.grid(row=2, column=1, sticky="nsew", padx=(10, 0))

# Prediction card
result = ctk.CTkFrame(
    right,
    fg_color="#DDF8EA",
    corner_radius=15
)
result.pack(fill="x", pady=5)

result_title = ctk.CTkLabel(
    result,
    text="▥  Prediction Results",
    font=("Arial", 20, "bold"),
    text_color="#14532D"
)
result_title.pack(anchor="w", padx=20, pady=15)

grade_label = ctk.CTkLabel(
    result,
    text="Predicted Grade",
    font=("Arial", 14),
    text_color="#334155"
)
grade_label.pack(pady=(5, 0))

grade_value = ctk.CTkLabel(
    result,
    text="-- / 20",
    font=("Arial", 34, "bold"),
    text_color="#4DA06C"
)
grade_value.pack(pady=5)

grade_bar = ctk.CTkProgressBar(result, width=300, height=14)
grade_bar.pack(pady=(0, 10))
grade_bar.set(0)

status_label = ctk.CTkLabel(
    result,
    text="Result: Waiting for prediction",
    font=("Arial", 16, "bold"),
    text_color="#14532D"
)
status_label.pack(pady=(0, 20))


# Recommendations card (takes the remaining space)
recommendations = ctk.CTkFrame(
    right,
    fg_color="#FFF2DC",
    corner_radius=15
)
recommendations.pack(fill="both", expand=True, pady=10)

recommendations_title = ctk.CTkLabel(
    recommendations,
    text="💡  Recommendations",
    font=("Arial", 19, "bold"),
    text_color="#92400E"
)
recommendations_title.pack(anchor="w", padx=20, pady=(15, 5))

# Scrollable textbox so ALL the advice is visible
recommendations_text = ctk.CTkTextbox(
    recommendations,
    font=("Arial", 13),
    text_color="#78350F",
    fg_color="transparent",
    wrap="word",
    height=200
)
recommendations_text.pack(fill="both", expand=True, padx=15, pady=(0, 15))
recommendations_text.insert("1.0", "Personalized advice will appear here.")
recommendations_text.configure(state="disabled")

# =========================
# 5.1 PAGES (sidebar navigation)
# =========================

history = []   # (n, g1, g2, prediction, level)
history_rows = []   # full rows (name, all values, prediction) used by the Progress page
last_values = None
last_prediction = None

HISTORY_FILE = os.path.join(os.path.dirname(__file__), "students_history.csv")


def load_history():
    """Reload the saved students when the program starts."""
    if not os.path.exists(HISTORY_FILE):
        return
    try:
        d = pd.read_csv(HISTORY_FILE)
        for i, r in enumerate(d.to_dict("records"), start=1):
            history.append((i, float(r["g1"]), float(r["g2"]),
                            float(r["predicted_g3"]), str(r["level"])))
            name = r.get("student", "Student")
            if not isinstance(name, str) or not name.strip():
                name = "Student"
            history_rows.append({**r, "student": name})
    except Exception:
        pass


def save_history_row(values, prediction, level, student="Student"):
    """Append one student to students_history.csv (opens in Excel)."""
    if os.path.exists(HISTORY_FILE):          # old file without a name column
        old = pd.read_csv(HISTORY_FILE)
        if "student" not in old.columns:
            old.insert(1, "student", "Student")
            old.to_csv(HISTORY_FILE, index=False)
    row = {"date": datetime.now().strftime("%Y-%m-%d %H:%M"),
           "student": student, **values,
           "predicted_g3": round(float(prediction), 2), "level": level}
    pd.DataFrame([row]).to_csv(
        HISTORY_FILE, mode="a", index=False,
        header=not os.path.exists(HISTORY_FILE))


def clear_history():
    history.clear()
    history_rows.clear()
    if os.path.exists(HISTORY_FILE):
        os.remove(HISTORY_FILE)
    refresh_history()
    refresh_analysis()


load_history()


def make_page(title):
    page = ctk.CTkFrame(main, fg_color="white", corner_radius=15)
    ctk.CTkLabel(
        page, text=title,
        font=("Arial", 22, "bold"), text_color="#10264D"
    ).pack(anchor="w", padx=25, pady=(20, 10))
    return page


def make_textbox(page):
    box = ctk.CTkTextbox(
        page, font=("Arial", 14), text_color="#334155",
        fg_color="transparent", wrap="word"
    )
    box.pack(fill="both", expand=True, padx=20, pady=(0, 20))
    box.configure(state="disabled")
    return box


def set_text(box, text):
    box.configure(state="normal")
    box.delete("1.0", "end")
    box.insert("1.0", text)
    box.configure(state="disabled")


home_page = make_page("⌂  Home")

# Optional picture: put home.png (or home.jpg / logo.png) next to main.py
HOME_IMAGE = None
try:
    from PIL import Image
    for _name in ("home.png", "home.jpg", "home.jpeg", "logo.png"):
        _path = os.path.join(os.path.dirname(__file__), _name)
        if os.path.exists(_path):
            _img = Image.open(_path)
            _img.thumbnail((120, 120))
            HOME_IMAGE = ctk.CTkImage(light_image=_img, dark_image=_img,
                                      size=_img.size)
            break
except Exception:
    HOME_IMAGE = None

banner = ctk.CTkFrame(home_page, fg_color="#10264D", corner_radius=20)
banner.pack(fill="x", padx=20, pady=(0, 15))

# Round badge with the graduation cap (or your own picture) in the center
circle = ctk.CTkFrame(
    banner, width=150, height=150, corner_radius=75,
    fg_color="#1E3A6E", border_width=3, border_color="#38BDF8"
)
circle.pack(pady=(25, 10))
circle.pack_propagate(False)
if HOME_IMAGE is not None:
    ctk.CTkLabel(circle, image=HOME_IMAGE, text="").place(
        relx=0.5, rely=0.5, anchor="center")
else:
    ctk.CTkLabel(circle, text="🎓", font=("Arial", 70)).place(
        relx=0.5, rely=0.5, anchor="center")

ctk.CTkLabel(
    banner, text="Student Success Prediction",
    font=("Arial", 30, "bold"), text_color="white"
).pack()

# small accent line
ctk.CTkFrame(banner, width=90, height=4, corner_radius=2,
             fg_color="#38BDF8").pack(pady=10)

ctk.CTkLabel(
    banner,
    text="Predict the final grade, understand the factors and get personalized advice.",
    font=("Arial", 14), text_color="#C5D4EA"
).pack()
ctk.CTkLabel(
    banner,
    text="تنبأ بالنقطة النهائية، افهم العوامل، واحصل على نصائح مخصصة",
    font=("Arial", 14), text_color="#C5D4EA"
).pack(pady=(4, 25))

# Statistic cards
stats_row = ctk.CTkFrame(home_page, fg_color="transparent")
stats_row.pack(fill="x", padx=14, pady=5)
stats_row.grid_columnconfigure((0, 1, 2), weight=1)

home_stats = {}
for i, (key, title, color) in enumerate([
    ("count", "Students predicted", "#DBEAFE"),
    ("avg", "Average grade", "#DDF8EA"),
    ("risk", "At risk (< 10)", "#FEE2E2"),
]):
    card = ctk.CTkFrame(stats_row, fg_color=color, corner_radius=12)
    card.grid(row=0, column=i, sticky="nsew", padx=6)
    value = ctk.CTkLabel(card, text="0", font=("Arial", 32, "bold"),
                         text_color="#10264D")
    value.pack(pady=(16, 0))
    ctk.CTkLabel(card, text=title, font=("Arial", 13),
                 text_color="#475569").pack(pady=(0, 16))
    home_stats[key] = value

# Quick access buttons
actions = ctk.CTkFrame(home_page, fg_color="transparent")
actions.pack(fill="x", padx=14, pady=15)
for _text, _page in [("＋  Add Student", "form"), ("🔮  What if?", "whatif"),
                     ("📊  Factors", "factors"), ("◷  Analysis", "analysis")]:
    ctk.CTkButton(
        actions, text=_text, height=46, font=("Arial", 14, "bold"),
        command=lambda p=_page: show_page(p)
    ).pack(side="left", expand=True, fill="x", padx=6)


def refresh_home():
    g = [h[3] for h in history]
    home_stats["count"].configure(text=str(len(g)))
    home_stats["avg"].configure(text=f"{sum(g) / len(g):.1f}" if g else "--")
    home_stats["risk"].configure(text=str(sum(x < 10 for x in g)))


analysis_page = make_page("◷  Analysis")
analysis_box = ctk.CTkTextbox(
    analysis_page, height=120, font=("Arial", 14),
    text_color="#334155", fg_color="transparent", wrap="word"
)
analysis_box.pack(fill="x", padx=20, pady=(0, 5))
analysis_box.configure(state="disabled")

chart_frame = ctk.CTkFrame(analysis_page, fg_color="transparent")
chart_frame.pack(fill="both", expand=True, padx=20, pady=(0, 15))

fig = Figure(figsize=(6, 3.2), dpi=100)
ax = fig.add_subplot(111)
canvas = FigureCanvasTkAgg(fig, master=chart_frame)
canvas.get_tk_widget().pack(fill="both", expand=True)


def draw_chart():
    ax.clear()
    ax.set_axis_on()
    if history:
        xs = [h[0] for h in history]
        ax.plot(xs, [h[1] for h in history], marker="o", label="G1")
        ax.plot(xs, [h[2] for h in history], marker="o", label="G2")
        ax.plot(xs, [h[3] for h in history], marker="o",
                linewidth=2.5, label="G3 (predicted)")
        ax.axhline(10, color="red", linestyle="--", linewidth=1)
        if len(xs) <= 15:
            ax.set_xticks(xs)
        ax.set_ylim(0, 20)
        ax.set_xlabel("Student #")
        ax.set_ylabel("Grade / 20")
        ax.set_title("G1 → G2 → predicted final grade (G3)")
        ax.legend()
        ax.grid(alpha=0.3)
    else:
        ax.text(0.5, 0.5, "No predictions yet", ha="center",
                va="center", transform=ax.transAxes)
        ax.set_axis_off()
    fig.tight_layout()
    canvas.draw()

reco_page = make_page("✦  Last Recommendations")
reco_box = make_textbox(reco_page)
set_text(reco_box, "No recommendations yet.\nلا توجد نصائح بعد.")

history_page = make_page("▤  Students History")
ctk.CTkButton(
    history_page, text="🗑  Clear history", width=160, height=36,
    fg_color="#B91C1C", hover_color="#991B1B",
    command=lambda: clear_history()
).pack(side="bottom", anchor="e", padx=20, pady=(0, 15))
history_box = make_textbox(history_page)

whatif_page = make_page("🔮  What if?  (curves)")

# ---------- ALL the variables of the model can be changed here ----------
WF_LABELS = {
    "absences": "Absences", "studytime": "Study time (1-4)",
    "failures": "Past failures (0-3)", "g1": "G1", "g2": "G2",
    "traveltime": "Travel time (1-4)", "freetime": "Free time (1-5)",
    "goout": "Going out (1-5)", "higher": "Wants higher education (0/1)",
    "internet": "Internet at home (0/1)", "dalc": "Alcohol on school days (1-5)",
}
WF_RANGES = {
    "absences": (0, 75), "studytime": (1, 4), "failures": (0, 3),
    "g1": (0, 20), "g2": (0, 20), "traveltime": (1, 4),
    "freetime": (1, 5), "goout": (1, 5), "higher": (0, 1),
    "internet": (0, 1), "dalc": (1, 5),
}
WF_DEFAULTS = {
    "absences": 4, "studytime": 2, "failures": 0, "g1": 11, "g2": 11,
    "traveltime": 1, "freetime": 3, "goout": 3, "higher": 1,
    "internet": 1, "dalc": 1,
}
wf_keys = [c.lower() for c in model.feature_names_in_ if c.lower() in WF_RANGES]
wf_label_to_key = {WF_LABELS[k]: k for k in wf_keys}

# Real data (needs student-mat.csv next to this file): students with G3 > 0
WF_DATA = None
try:
    _wf_path = os.path.join(os.path.dirname(__file__), "student-mat.csv")
    _wf = pd.read_csv(_wf_path, sep=";")
    for _wf_c in ["G1", "G2", "G3"]:
        _wf[_wf_c] = pd.to_numeric(_wf[_wf_c])
    _wf["higher"] = (_wf["higher"] == "yes").astype(int)
    _wf["internet"] = (_wf["internet"] == "yes").astype(int)
    _wf = _wf[_wf["G3"] > 0]
    _wf.columns = [c.lower() for c in _wf.columns]
    WF_DATA = _wf
except Exception:
    WF_DATA = None

ctk.CTkLabel(
    whatif_page,
    text=("Move any slider: the curve shows how the final grade (G3) changes with that variable.\n"
          "حرّك أي شريط: المنحنى يوضح كيف تتغير النقطة النهائية G3 مع هذا العامل."),
    font=("Arial", 12), text_color="#64748B", justify="left"
).pack(anchor="w", padx=25, pady=(0, 4))

sliders = {}
wf_grid = ctk.CTkFrame(whatif_page, fg_color="transparent")
wf_grid.pack(fill="x", padx=15)
wf_grid.grid_columnconfigure((0, 1), weight=1)


def make_slider(key, label, lo, hi, idx):
    cell = ctk.CTkFrame(wf_grid, fg_color="transparent")
    cell.grid(row=idx // 2, column=idx % 2, sticky="ew", padx=10, pady=1)
    lbl = ctk.CTkLabel(cell, text=label, width=235, anchor="w",
                       font=("Arial", 12, "bold"), text_color="#334155")
    lbl.pack(side="left")
    sl = ctk.CTkSlider(cell, from_=lo, to=hi, number_of_steps=hi - lo,
                       command=lambda _v, k=key: update_whatif(k))
    sl.pack(side="left", fill="x", expand=True, padx=8)
    sliders[key] = (sl, lbl, label)


for _i, _k in enumerate(wf_keys):
    make_slider(_k, WF_LABELS[_k], WF_RANGES[_k][0], WF_RANGES[_k][1], _i)

wf_top = ctk.CTkFrame(whatif_page, fg_color="transparent")
wf_top.pack(fill="x", padx=25, pady=(6, 0))
ctk.CTkLabel(wf_top, text="Curve of:", font=("Arial", 13, "bold"),
             text_color="#334155").pack(side="left")
wf_menu = ctk.CTkOptionMenu(
    wf_top, values=list(wf_label_to_key.keys()), width=270,
    command=lambda _v: update_whatif()
)
wf_menu.pack(side="left", padx=10)
wf_menu.set(WF_LABELS["absences"] if "absences" in wf_keys
            else list(wf_label_to_key.keys())[0])

whatif_result = ctk.CTkLabel(
    wf_top, text="", font=("Arial", 16, "bold"), text_color="#10264D"
)
whatif_result.pack(side="right")

# the explanation text is packed first (at the bottom) so it is never cut
wf_text = ctk.CTkLabel(
    whatif_page, text="", font=("Arial", 12), text_color="#334155",
    justify="left", wraplength=900
)
wf_text.pack(side="bottom", anchor="w", padx=25, pady=(0, 10))

fig_w = Figure(figsize=(8, 3.3), dpi=100)
ax_w = fig_w.add_subplot(111)
canvas_w = FigureCanvasTkAgg(fig_w, master=whatif_page)
canvas_w.get_tk_widget().pack(fill="both", expand=True, padx=20, pady=(4, 4))


def observed_curve(key):
    """Average real G3 for each value (or group of values) of the variable."""
    if WF_DATA is None or key not in WF_DATA.columns:
        return [], []
    d = WF_DATA[[key, "g3"]].copy()
    if d[key].nunique() <= 6:
        g = d.groupby(key)["g3"].agg(["mean", "count"])
        g["x"] = g.index
    else:
        if key == "absences":
            d["_bin"] = pd.cut(d[key], [-1, 0, 2, 4, 6, 8, 10, 14, 20, 80])
        else:
            d["_bin"] = pd.cut(d[key], 8)
        g = d.groupby("_bin", observed=True).agg(
            x=(key, "mean"), mean=("g3", "mean"), count=("g3", "count"))
    g = g[g["count"] >= 5]          # ignore groups that are too small
    return list(g["x"]), list(g["mean"])


def draw_whatif_chart(key, v):
    lo, hi = WF_RANGES[key]
    xs = list(range(lo, hi + 1))
    ax_w.clear()
    ox, oy = observed_curve(key)
    if ox:
        ax_w.plot(ox, oy, marker="o", linewidth=2.5, color="#B45309",
                  label="Average in the data (G3 > 0)")
    ax_w.plot(xs, [max(0, min(20, predict_with({**v, key: x}))) for x in xs],
              linestyle="--", color="#2563EB", label="Model (other values fixed)")
    ax_w.plot([v[key]], [max(0, min(20, predict_with(v)))], linestyle="none",
              marker="*", markersize=16, color="#15803D", label="Current value")
    ax_w.axhline(10, color="red", linestyle=":", linewidth=1)
    ax_w.set_ylim(0, 20)
    if hi - lo <= 5:
        ax_w.set_xticks(xs)
    ax_w.set_xlabel(WF_LABELS[key])
    ax_w.set_ylabel("Final grade G3 / 20")
    ax_w.set_title(f"Final grade G3 vs {WF_LABELS[key].split(' (')[0]}")
    ax_w.grid(alpha=0.3)
    ax_w.legend(fontsize=8, loc="lower right")
    fig_w.tight_layout()
    canvas_w.draw()


def relation_text(key, v):
    lo, hi = WF_RANGES[key]
    name = WF_LABELS[key].split(" (")[0]
    lines = []
    if WF_DATA is not None and key in WF_DATA.columns:
        r = float(WF_DATA[key].corr(WF_DATA["g3"]))
        a = abs(r)
        if a < 0.10:
            verdict = "almost no relation | علاقة شبه معدومة"
        else:
            power = "weak" if a < 0.3 else ("moderate" if a < 0.6 else "strong")
            if r < 0:
                verdict = (f"{power}: the grade tends to DECREASE when {name} increases | "
                           f"كلما زاد {name} ينقص المعدل")
            else:
                verdict = (f"{power}: the grade tends to INCREASE when {name} increases | "
                           f"كلما زاد {name} يزيد المعدل")
        lines.append(f"In the data: r = {r:+.2f} → {verdict}")
    e = (predict_with({**v, key: hi}) - predict_with({**v, key: lo}))
    lines.append(f"In the model (other values fixed): {lo} → {hi} changes G3 by {e:+.2f} points "
                 "(G1 and G2 explain most of G3, so other effects look small).")
    lines.append("Correlation is not proof of cause and effect. | الارتباط ليس دليلاً على السببية.")
    return "\n".join(lines)


def update_whatif(changed=None):
    base = dict(last_values) if last_values else dict(WF_DEFAULTS)
    v = dict(base)
    for key, (sl, lbl, label) in sliders.items():
        v[key] = int(round(sl.get()))
        lbl.configure(text=f"{label}:  {v[key]}")
    if changed in WF_LABELS:
        wf_menu.set(WF_LABELS[changed])
    key = wf_label_to_key[wf_menu.get()]

    new = max(0, min(20, predict_with(v)))
    if last_values is None:
        whatif_result.configure(
            text=f"G3 = {new:.2f} / 20  (default student)", text_color="#10264D")
    else:
        diff = new - last_prediction
        sign = "+" if diff >= 0 else ""
        whatif_result.configure(
            text=f"G3: {last_prediction:.2f} → {new:.2f} / 20  ({sign}{diff:.2f})",
            text_color="#15803D" if diff >= 0 else "#B91C1C")

    draw_whatif_chart(key, v)
    wf_text.configure(text=relation_text(key, v))


def load_whatif():
    src = last_values if last_values is not None else WF_DEFAULTS
    for key, (sl, lbl, label) in sliders.items():
        sl.set(src[key])
    update_whatif()


# =========================================================
# 🎯 GOAL MODE  |  🗓 STUDY PLAN  |  📈 PROGRESS
# =========================================================
def _clamp20(x):
    return max(0.0, min(20.0, float(x)))


def _fmt(key, value):
    if key in ("higher", "internet"):
        return "Yes" if value >= 1 else "No"
    return f"{value:g}"


def make_split(page, left_width):
    """Text box on the left, space for a chart on the right."""
    body = ctk.CTkFrame(page, fg_color="transparent")
    body.pack(fill="both", expand=True, padx=15, pady=(4, 12))
    box = ctk.CTkTextbox(
        body, width=left_width, font=("Arial", 13), text_color="#334155",
        fg_color="#F8FAFC", wrap="word", corner_radius=10
    )
    box.pack(side="left", fill="y", padx=(5, 10))
    box.configure(state="disabled")
    chart_holder = ctk.CTkFrame(body, fg_color="transparent")
    chart_holder.pack(side="left", fill="both", expand=True)
    return box, chart_holder


# ---------------------------------------------------------
# 🎯 GOAL MODE: "what must change to reach my target grade?"
# ---------------------------------------------------------
GOAL_ACTIONS = {            # key: (direction, limit, step)
    "absences": (-1, 0, 2),
    "studytime": (+1, 4, 1),
    "goout": (-1, 1, 1),
    "dalc": (-1, 1, 1),
    "higher": (+1, 1, 1),
}
GOAL_NAMES = {
    "absences": ("Absences", "الغيابات"),
    "studytime": ("Study time level", "مستوى وقت المراجعة"),
    "goout": ("Going out", "الخروج مع الأصدقاء"),
    "dalc": ("Alcohol on school days", "الكحول في أيام الدراسة"),
    "higher": ("Wants higher education", "الرغبة في الدراسة العليا"),
}

goal_page = make_page("🎯  Goal mode")
ctk.CTkLabel(
    goal_page,
    text=("Choose a target grade: the app searches (with the model) which habits to change to get closer to it.\n"
          "اختر معدلاً مستهدفاً: يبحث التطبيق (بواسطة النموذج) عن العادات التي يجب تغييرها للاقتراب منه."),
    font=("Arial", 12), text_color="#64748B", justify="left"
).pack(anchor="w", padx=25, pady=(0, 4))

goal_top = ctk.CTkFrame(goal_page, fg_color="transparent")
goal_top.pack(fill="x", padx=25, pady=(2, 0))
ctk.CTkLabel(goal_top, text="Target grade:", font=("Arial", 13, "bold"),
             text_color="#334155").pack(side="left")
goal_label = ctk.CTkLabel(goal_top, text="14 / 20", width=70,
                          font=("Arial", 14, "bold"), text_color="#15803D")
goal_slider = ctk.CTkSlider(
    goal_top, from_=10, to=20, number_of_steps=10, width=260,
    command=lambda v: goal_label.configure(text=f"{int(round(v))} / 20"))
goal_slider.pack(side="left", padx=10)
goal_label.pack(side="left")
ctk.CTkButton(goal_top, text="🎯  Find the plan", width=150, height=34,
              command=lambda: run_goal()).pack(side="left", padx=15)

goal_box, _goal_holder = make_split(goal_page, 470)
fig_g = Figure(figsize=(5.2, 3.8), dpi=100)
ax_g = fig_g.add_subplot(111)
canvas_g = FigureCanvasTkAgg(fig_g, master=_goal_holder)
canvas_g.get_tk_widget().pack(fill="both", expand=True)


def goal_plan(base, target):
    """Greedy search: apply the habit change that raises the grade the most."""
    cur = dict(base)
    for _ in range(300):
        now = predict_with(cur)
        if now >= target:
            break
        best = None
        for k, (d, lim, step) in GOAL_ACTIONS.items():
            if k not in cur:
                continue
            nv = cur[k] + d * step
            nv = max(nv, lim) if d < 0 else min(nv, lim)
            if (d < 0 and nv >= cur[k]) or (d > 0 and nv <= cur[k]):
                continue
            gain = predict_with({**cur, k: nv}) - now
            if gain > 0.005 and (best is None or gain > best[1]):   # ignore negligible effects
                best = (k, gain, nv)
        if best is None:
            break
        cur[best[0]] = best[2]
    return cur


def needed_g2(cur, target):
    for g2_try in range(0, 21):
        if predict_with({**cur, "g2": g2_try}) >= target:
            return g2_try
    return None


def run_goal():
    base = dict(last_values) if last_values else dict(WF_DEFAULTS)
    target = int(round(goal_slider.get()))
    goal_label.configure(text=f"{target} / 20")
    now = _clamp20(predict_with(base))
    plan = goal_plan(base, target)
    after = _clamp20(predict_with(plan))
    g2n = needed_g2(plan, target)

    en = []
    ar = []
    if last_values is None:
        en.append("No prediction yet: using a default student (make a prediction first to use your own data).")
        ar.append("لا يوجد تنبؤ بعد: طالب افتراضي (اعمل تنبؤاً أولاً لاستعمال بياناتك).")
        en.append("")
        ar.append("")
    en.append(f"Goal: {target}/20   |   Now: {now:.2f}   |   With habit changes: {after:.2f}")
    ar.append(f"الهدف {target}/20  |  الآن {now:.2f}  |  بعد تغيير العادات {after:.2f}")

    if now >= target:
        en.append("\n🎉 You already reach this goal. Keep your habits!")
        ar.append("\n🎉 أنت تحقق هذا الهدف بالفعل، حافظ على عاداتك!")
    else:
        changes = [(k, base[k], plan[k]) for k in GOAL_ACTIONS
                   if k in plan and plan[k] != base[k]]
        if changes:
            en.append("\nHabit changes to try (according to the model):")
            ar.append("\nتغييرات في العادات (حسب النموذج):")
            for k, a, b in changes:
                gain = predict_with({**base, k: b}) - predict_with(base)
                en.append(f"• {GOAL_NAMES[k][0]}: {_fmt(k, a)} → {_fmt(k, b)}   ({gain:+.2f})")
                ar.append(f"• {GOAL_NAMES[k][1]}: {_fmt(k, a)} → {_fmt(k, b)}   ({gain:+.2f})")
        else:
            en.append("\nNo habit change improves the grade according to the model.")
            ar.append("\nلا توجد عادة تحسّن المعدل حسب النموذج.")
        if g2n is not None and g2n != base["g2"]:
            en.append(f"\nMain lever: the second-period grade G2. To reach {target} you need about "
                      f"G2 = {g2n} (now {base['g2']:g}).")
            ar.append(f"\nأهم عامل هو نقطة الفصل الثاني G2: للوصول إلى {target} تحتاج حوالي "
                      f"G2 = {g2n} (الآن {base['g2']:g}).")
        elif g2n is None:
            en.append(f"\n{target}/20 is not reachable with these changes, even with G2 = 20.")
            ar.append(f"\nلا يمكن الوصول إلى {target}/20 بهذه التغييرات حتى مع G2 = 20.")
        en.append("\nNote: habit effects are small because G1 and G2 explain most of the final grade.")
        ar.append("\nملاحظة: تأثير العادات صغير لأن G1 و G2 يفسران أغلب النقطة النهائية.")

    set_text(goal_box, "\n".join(en) + "\n\n" + "─" * 22 + "\n\n" + "\n".join(ar))

    labels = ["Now", "With habit\nchanges", "Goal"]
    vals = [now, after, target]
    colors = ["#94A3B8", "#2563EB", "#15803D"]
    if g2n is not None and g2n != base["g2"] and now < target:
        labels.append(f"With\nG2 = {g2n}")
        vals.append(_clamp20(predict_with({**plan, "g2": g2n})))
        colors.append("#B45309")
    ax_g.clear()
    bars = ax_g.bar(labels, vals, color=colors)
    for b, val in zip(bars, vals):
        ax_g.text(b.get_x() + b.get_width() / 2, val + 0.3, f"{val:.1f}",
                  ha="center", fontsize=10, fontweight="bold")
    ax_g.axhline(target, color="#15803D", linestyle="--", linewidth=1)
    ax_g.axhline(10, color="red", linestyle=":", linewidth=1)
    ax_g.set_ylim(0, 21)
    ax_g.set_ylabel("Final grade G3 / 20")
    ax_g.set_title("Path to the goal")
    ax_g.tick_params(axis="x", labelsize=9)
    fig_g.tight_layout()
    canvas_g.draw()


def load_goal():
    base = dict(last_values) if last_values else dict(WF_DEFAULTS)
    now = _clamp20(predict_with(base))
    goal_slider.set(min(20, max(10, int(now) + 2)))
    run_goal()


# ---------------------------------------------------------
# 🗓 STUDY PLAN: a weekly timetable built from the student's data
# ---------------------------------------------------------
PLAN_DAYS = [("Mon", "الإثنين"), ("Tue", "الثلاثاء"), ("Wed", "الأربعاء"),
             ("Thu", "الخميس"), ("Fri", "الجمعة"), ("Sat", "السبت"), ("Sun", "الأحد")]
PLAN_HOURS = {1: 1.5, 2: 3.5, 3: 7.5, 4: 12.0}
PLAN_LEVEL_TEXT = {1: "< 2 h", 2: "2-5 h", 3: "5-10 h", 4: "> 10 h"}
PLAN_FOCUS = ["Difficult subjects", "Homework and exercises", "Review the week's lessons",
              "Weak topics", "Past exams and practice", "Weekly revision",
              "Light review + rest"]
PLAN_CHOICES = ["Auto (recommended)", "Level 1 (< 2 h)", "Level 2 (2-5 h)",
                "Level 3 (5-10 h)", "Level 4 (> 10 h)"]

plan_page = make_page("🗓  Weekly study plan")
ctk.CTkLabel(
    plan_page,
    text=("A weekly timetable built from the student's data (study time, going out, travel, absences).\n"
          "جدول أسبوعي مبني على بيانات الطالب (وقت المراجعة، الخروج، الطريق، الغيابات)."),
    font=("Arial", 12), text_color="#64748B", justify="left"
).pack(anchor="w", padx=25, pady=(0, 4))

plan_top = ctk.CTkFrame(plan_page, fg_color="transparent")
plan_top.pack(fill="x", padx=25, pady=(2, 0))
ctk.CTkLabel(plan_top, text="Study level:", font=("Arial", 13, "bold"),
             text_color="#334155").pack(side="left")
plan_menu = ctk.CTkOptionMenu(plan_top, values=PLAN_CHOICES, width=220,
                              command=lambda _v: draw_plan())
plan_menu.pack(side="left", padx=10)
plan_menu.set(PLAN_CHOICES[0])

plan_box, _plan_holder = make_split(plan_page, 520)
fig_pl = Figure(figsize=(4.8, 3.8), dpi=100)
ax_pl = fig_pl.add_subplot(111)
canvas_pl = FigureCanvasTkAgg(fig_pl, master=_plan_holder)
canvas_pl.get_tk_widget().pack(fill="both", expand=True)


def _hours_text(h):
    m = int(round(h * 60))
    return f"{m // 60}h{m % 60:02d}" if m >= 60 else f"{m} min"


def _slot(start_h, dur_h):
    s = int(start_h * 60)
    e = s + int(round(dur_h * 60))
    return f"{s // 60:02d}:{s % 60:02d}-{e // 60:02d}:{e % 60:02d}"


def build_plan(base, choice):
    cur_level = int(round(base["studytime"]))
    pred = _clamp20(predict_with(base))
    if choice.startswith("Level"):
        level = int(choice.split()[1])
    else:
        level = min(4, cur_level + 1)
        if pred < 10:
            level = max(level, 3)
        elif pred >= 14:
            level = max(cur_level, 2)
    weights = [1.0, 1.0, 1.0, 1.0, 1.0, 1.3, 0.8]          # Mon ... Sun
    goout = base.get("goout", 3)
    if goout >= 4:                      # lighter days for going out (Fri, Sat)
        weights[4] *= 0.4
        weights[5] *= 0.5
    elif goout == 3:
        weights[4] *= 0.6
    hours = PLAN_HOURS[level]
    per_day = [round(hours * w / sum(weights) * 4) / 4 for w in weights]
    return cur_level, level, per_day, pred


def draw_plan():
    base = dict(last_values) if last_values else dict(WF_DEFAULTS)
    cur_level, level, per_day, pred = build_plan(base, plan_menu.get())
    total = sum(per_day)

    en = []
    ar = []
    if last_values is None:
        en.append("No prediction yet: using a default student.")
        ar.append("لا يوجد تنبؤ بعد: طالب افتراضي.")
        en.append("")
        ar.append("")
    en.append(f"Now: level {cur_level} ({PLAN_LEVEL_TEXT[cur_level]} per week)  →  "
              f"Plan: level {level} ≈ {total:.1f} h per week")
    ar.append(f"الآن: المستوى {cur_level}  ←  الخطة: المستوى {level} ≈ {total:.1f} ساعة أسبوعياً")
    en.append("")

    focus_list = list(PLAN_FOCUS)
    if base.get("g2", 0) < base.get("g1", 0):
        focus_list[0] = "Topics where your grade dropped"
    for i, ((d_en, d_ar), h) in enumerate(zip(PLAN_DAYS, per_day)):
        if h <= 0:
            en.append(f"{d_en} | {d_ar}   rest")
            continue
        start = 10.0 if i >= 5 else 17.0
        en.append(f"{d_en} | {d_ar}   {_slot(start, h)}  ({_hours_text(h)})  - {focus_list[i]}")

    en.append("\nMethod: 45 min study + 10 min break.")
    ar.append("\nالطريقة: 45 دقيقة دراسة + 10 دقائق راحة.")
    if base.get("absences", 0) >= 10:
        en.append("• +20 min catch-up on missed lessons (Mon to Thu).")
        ar.append("• +20 دقيقة لتعويض الدروس الفائتة (من الإثنين إلى الخميس).")
    if base.get("traveltime", 1) >= 3:
        en.append("• +15 min review during the trip to school.")
        ar.append("• +15 دقيقة مراجعة أثناء الطريق إلى المدرسة.")
    if base.get("goout", 3) >= 4:
        en.append("• Going-out days (Fri, Sat) are kept lighter: study first, then go out.")
        ar.append("• أيام الخروج (الجمعة والسبت) أخف: ادرس أولاً ثم اخرج.")
    if pred < 10:
        en.append("• Your predicted grade is low: ask a teacher or a classmate for help each week.")
        ar.append("• معدلك المتوقع ضعيف: اطلب مساعدة أستاذ أو زميل كل أسبوع.")

    set_text(plan_box, "\n".join(en) + "\n\n" + "─" * 22 + "\n\n" + "\n".join(ar))

    ax_pl.clear()
    bars = ax_pl.bar([d[0] for d in PLAN_DAYS], per_day,
                     color=["#2563EB"] * 4 + ["#94A3B8", "#94A3B8", "#15803D"])
    for b, h in zip(bars, per_day):
        if h > 0:
            ax_pl.text(b.get_x() + b.get_width() / 2, h + 0.03, f"{h:g}h",
                       ha="center", fontsize=9)
    ax_pl.set_ylabel("Study hours")
    ax_pl.set_title(f"Weekly plan: {total:.1f} h")
    ax_pl.set_ylim(0, max(per_day + [1]) * 1.25)
    fig_pl.tight_layout()
    canvas_pl.draw()


# ---------------------------------------------------------
# 📈 PROGRESS: follow the same student over time (by name / ID)
# ---------------------------------------------------------
progress_page = make_page("📈  Student progress")
ctk.CTkLabel(
    progress_page,
    text=("Type the same student name / ID in the form for each prediction to follow his progress.\n"
          "اكتب نفس اسم/رقم الطالب في كل تنبؤ لمتابعة تطوره."),
    font=("Arial", 12), text_color="#64748B", justify="left"
).pack(anchor="w", padx=25, pady=(0, 4))

progress_top = ctk.CTkFrame(progress_page, fg_color="transparent")
progress_top.pack(fill="x", padx=25, pady=(2, 0))
ctk.CTkLabel(progress_top, text="Student:", font=("Arial", 13, "bold"),
             text_color="#334155").pack(side="left")
progress_menu = ctk.CTkOptionMenu(progress_top, values=["-"], width=220,
                                  command=lambda _v: draw_progress())
progress_menu.pack(side="left", padx=10)

progress_box, _progress_holder = make_split(progress_page, 470)
fig_pr = Figure(figsize=(5.2, 3.8), dpi=100)
ax_pr = fig_pr.add_subplot(111)
canvas_pr = FigureCanvasTkAgg(fig_pr, master=_progress_holder)
canvas_pr.get_tk_widget().pack(fill="both", expand=True)


def refresh_progress():
    names = []
    for r in history_rows:
        if r["student"] not in names:
            names.append(r["student"])
    if not names:
        progress_menu.configure(values=["-"])
        progress_menu.set("-")
        set_text(progress_box, "No students yet.\nلا يوجد طلبة بعد.")
        ax_pr.clear()
        ax_pr.text(0.5, 0.5, "No data yet", ha="center", va="center",
                   transform=ax_pr.transAxes)
        ax_pr.set_axis_off()
        canvas_pr.draw()
        return
    progress_menu.configure(values=names)
    if progress_menu.get() not in names:
        progress_menu.set(history_rows[-1]["student"])
    draw_progress()


def draw_progress():
    who = progress_menu.get()
    rows = [r for r in history_rows if r["student"] == who]
    if not rows:
        return
    xs = list(range(1, len(rows) + 1))
    ax_pr.clear()
    ax_pr.set_axis_on()
    ax_pr.plot(xs, [r["g1"] for r in rows], marker="s", linestyle="--",
               linewidth=1, color="#94A3B8", label="G1")
    ax_pr.plot(xs, [r["g2"] for r in rows], marker="s", linestyle="--",
               linewidth=1, color="#B45309", label="G2")
    ax_pr.plot(xs, [r["predicted_g3"] for r in rows], marker="o",
               linewidth=2.5, color="#2563EB", label="Predicted G3")
    ax_pr.axhline(10, color="red", linestyle=":", linewidth=1)
    ax_pr.set_ylim(0, 20)
    if len(xs) <= 12:
        ax_pr.set_xticks(xs)
    ax_pr.set_xlabel("Prediction #")
    ax_pr.set_ylabel("Grade / 20")
    ax_pr.set_title(f"Progress of {who}")
    ax_pr.grid(alpha=0.3)
    ax_pr.legend(fontsize=8)
    fig_pr.tight_layout()
    canvas_pr.draw()

    first, last = rows[0], rows[-1]
    change = last["predicted_g3"] - first["predicted_g3"]
    en = [f"Student: {who}   ({len(rows)} prediction{'s' if len(rows) > 1 else ''})",
          f"First: {first['date']}   →   {first['predicted_g3']:.2f}  ({first['level']})",
          f"Last : {last['date']}   →   {last['predicted_g3']:.2f}  ({last['level']})"]
    ar = []
    if len(rows) == 1:
        en.append("\nMake another prediction with the same name (after changing the data) to see his progress.")
        ar.append("اعمل تنبؤاً آخر بنفس الاسم (بعد تغيير البيانات) لمتابعة تطوره.")
    else:
        if change > 0.3:
            trend, trend_ar = "Improving 📈", "في تحسن 📈"
        elif change < -0.3:
            trend, trend_ar = "Declining 📉", "في تراجع 📉"
        else:
            trend, trend_ar = "Stable ➖", "مستقر ➖"
        en.append(f"\nChange: {change:+.2f} points   →   {trend}")
        ar.append(f"التغير: {change:+.2f} نقطة   ←   {trend_ar}")
        fv = {k: first[k] for k in WF_LABELS if k in first}
        lv = {k: last[k] for k in WF_LABELS if k in last}
        diffs = [k for k in fv if k in lv and fv[k] != lv[k]]
        if diffs:
            en.append("\nWhat changed between the first and the last prediction:")
            for k in diffs:
                eff = predict_with({**fv, k: lv[k]}) - predict_with(fv)
                arrow = "↑" if lv[k] > fv[k] else "↓"
                en.append(f"• {WF_LABELS[k].split(' (')[0]}: {_fmt(k, fv[k])} → {_fmt(k, lv[k])} {arrow}"
                          f"   (model effect {eff:+.2f})")
        else:
            en.append("\nNo input changed between the first and the last prediction.")
    set_text(progress_box, "\n".join(en) + ("\n\n" + "─" * 22 + "\n\n" + "\n".join(ar) if ar else ""))


# ---------- FACTORS page: does each variable really affect the grade? ----------
FACTOR_LABELS = {
    "absences": "Absences", "studytime": "Study time (1-4)",
    "failures": "Past failures", "g1": "G1", "g2": "G2",
    "traveltime": "Travel time (1-4)", "freetime": "Free time (1-5)",
    "goout": "Going out (1-5)", "higher": "Wants higher education (0/1)",
    "dalc": "Alcohol on school days (1-5)",
}
FACTOR_RANGES = {
    "absences": (0, 30), "studytime": (1, 4), "failures": (0, 3),
    "g1": (0, 20), "g2": (0, 20), "traveltime": (1, 4),
    "freetime": (1, 5), "goout": (1, 5), "higher": (0, 1), "dalc": (1, 5),
}
DEFAULT_VALUES = {
    "absences": 4, "studytime": 2, "failures": 0, "g1": 11, "g2": 11,
    "traveltime": 1, "freetime": 3, "goout": 3, "higher": 1,
    "internet": 1, "dalc": 1,
}
factor_keys = [c.lower() for c in model.feature_names_in_
               if c.lower() in FACTOR_RANGES]
label_to_key = {FACTOR_LABELS[k]: k for k in factor_keys}

# Correlation with G3 (only if student-mat.csv is next to this file)
corr_with_g3 = {}
try:
    _csv = os.path.join(os.path.dirname(__file__), "student-mat.csv")
    _df = pd.read_csv(_csv, sep=";")
    _df["higher"] = (_df["higher"] == "yes").astype(int)
    for _c in ["G1", "G2", "G3"]:
        _df[_c] = pd.to_numeric(_df[_c])
    _df = _df[_df["G3"] > 0]
    _df.columns = [c.lower() for c in _df.columns]
    for _k in FACTOR_RANGES:
        if _k in _df.columns:
            corr_with_g3[_k] = float(_df[_k].corr(_df["g3"]))
except Exception:
    corr_with_g3 = {}


def predict_with(values):
    row = {c: values[c.lower()] for c in model.feature_names_in_}
    return float(model.predict(pd.DataFrame([row]))[0])


factors_page = make_page("📊  Factors")

top_f = ctk.CTkFrame(factors_page, fg_color="transparent")
top_f.pack(fill="x", padx=25, pady=(0, 5))
ctk.CTkLabel(top_f, text="Variable:", font=("Arial", 14, "bold"),
             text_color="#334155").pack(side="left")
factor_menu = ctk.CTkOptionMenu(
    top_f, values=list(label_to_key.keys()), width=260,
    command=lambda _v: draw_factors()
)
factor_menu.pack(side="left", padx=10)
factor_menu.set(FACTOR_LABELS.get("studytime", list(label_to_key.keys())[0]))

fig_f = Figure(figsize=(8, 3.6), dpi=100)
ax_left = fig_f.add_subplot(121)
ax_right = fig_f.add_subplot(122)
canvas_f = FigureCanvasTkAgg(fig_f, master=factors_page)
canvas_f.get_tk_widget().pack(fill="both", expand=True, padx=20, pady=5)

factor_text = ctk.CTkLabel(
    factors_page, text="", font=("Arial", 13), text_color="#334155",
    justify="left", wraplength=900
)
factor_text.pack(anchor="w", padx=25, pady=(0, 15))


def draw_factors():
    base = dict(last_values) if last_values else dict(DEFAULT_VALUES)
    key = label_to_key[factor_menu.get()]
    lo, hi = FACTOR_RANGES[key]

    # Left: predicted G3 when ONLY this variable changes
    xs = list(range(lo, hi + 1))
    ys = []
    for x in xs:
        v = dict(base)
        v[key] = x
        ys.append(predict_with(v))
    ax_left.clear()
    ax_left.plot(xs, ys, marker="o")
    ax_left.set_ylim(0, 20)
    ax_left.set_xlabel(FACTOR_LABELS[key])
    ax_left.set_ylabel("Predicted G3 / 20")
    ax_left.set_title("Effect of this variable alone")
    ax_left.grid(alpha=0.3)

    # Right: effect of every variable over its full range
    effects = {}
    for k in factor_keys:
        a, b = FACTOR_RANGES[k]
        v1, v2 = dict(base), dict(base)
        v1[k], v2[k] = a, b
        effects[k] = predict_with(v2) - predict_with(v1)
    order = sorted(effects, key=lambda k: abs(effects[k]))
    ax_right.clear()
    ax_right.barh([FACTOR_LABELS[k].split(" (")[0] for k in order],
                  [effects[k] for k in order],
                  color=["#15803D" if effects[k] >= 0 else "#B91C1C" for k in order])
    ax_right.axvline(0, color="black", linewidth=0.8)
    ax_right.set_title("Change in G3 (min → max)")
    ax_right.tick_params(axis="y", labelsize=8)
    fig_f.tight_layout()
    canvas_f.draw()

    # Text verdict
    e = effects[key]
    m = abs(e)
    if m < 0.3:
        strength = "almost no effect | تأثير شبه معدوم"
    elif m < 1:
        strength = "weak effect | تأثير ضعيف"
    elif m < 3:
        strength = "moderate effect | تأثير متوسط"
    else:
        strength = "strong effect | تأثير قوي"
    who = "last predicted student" if last_values else "a default student"
    txt = (f"{FACTOR_LABELS[key]}: from {lo} to {hi} changes G3 by {e:+.2f} points "
           f"→ {strength}\n(based on {who})")
    if key in corr_with_g3:
        txt += f"\nCorrelation with G3 in the data: r = {corr_with_g3[key]:+.2f}"
    txt += ("\nThis is what the model learned from the data, not proof of cause and effect.\n"
            "هذا ما تعلّمه النموذج من البيانات وليس إثباتاً للسببية.")
    factor_text.configure(text=txt)


pages = {
    "home": home_page,
    "whatif": whatif_page,
    "goal": goal_page,
    "plan": plan_page,
    "progress": progress_page,
    "factors": factors_page,
    "analysis": analysis_page,
    "reco": reco_page,
    "history": history_page,
}


def refresh_analysis():
    draw_chart()
    if not history:
        set_text(analysis_box, "No predictions yet.\nلا توجد تنبؤات بعد.")
        return
    grades = [h[3] for h in history]
    set_text(
        analysis_box,
        f"Predictions made : {len(grades)}\n"
        f"Average grade    : {sum(grades) / len(grades):.2f} / 20\n"
        f"Best grade       : {max(grades):.2f} / 20\n"
        f"Lowest grade     : {min(grades):.2f} / 20\n"
        f"At risk (< 10)   : {sum(g < 10 for g in grades)}"
    )


def refresh_history():
    if not history:
        set_text(history_box, "No students yet.\nلا يوجد طلبة بعد.")
        return
    lines = []
    for idx, (n, g1, g2, p, lvl) in enumerate(history):
        who = history_rows[idx]["student"] if idx < len(history_rows) else "Student"
        lines.append(f"#{n}   {who}   G1 = {g1:g}   G2 = {g2:g}   "
                     f"Predicted = {p:.2f} / 20   ({lvl})")
    set_text(history_box, "\n\n".join(lines))


def show_page(name):
    # hide everything
    form.grid_remove()
    right.grid_remove()
    for p in pages.values():
        p.grid_remove()

    # show the chosen page
    if name == "form":
        form.grid()
        right.grid()
    else:
        if name == "home":
            refresh_home()
        elif name == "whatif":
            load_whatif()
        elif name == "goal":
            load_goal()
        elif name == "plan":
            draw_plan()
        elif name == "progress":
            refresh_progress()
        elif name == "factors":
            draw_factors()
        elif name == "analysis":
            refresh_analysis()
        elif name == "history":
            refresh_history()
        pages[name].grid(row=2, column=0, columnspan=2,
                         sticky="nsew", pady=5)

    # highlight the active menu button
    done = False
    for page, btn in menu_buttons:
        if page == name and not done:
            btn.configure(fg_color="#294879")
            done = True
        else:
            btn.configure(fg_color="transparent")


show_page("home")

# =========================
# 6. FOOTER
# =========================

footer = ctk.CTkLabel(
    main,
    text="Data-driven insights for a brighter academic journey.",
    font=("Arial", 12),
    text_color="#64748B"
)
footer.grid(row=3, column=0, columnspan=2, pady=12)

# =========================
# 7. RUN APPLICATION
# =========================

app.mainloop()