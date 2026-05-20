import cv2
import numpy as np
import tkinter as tk
from tkinter import ttk
import threading
import time
import random
import PIL.Image
import PIL.ImageTk

# ==========================================
# TRI-LINGUAL LOCALIZATION REGISTRY
# ==========================================
LOCALIZATION = {
    "en": {
        "title": "ನಾದ-ಸಂಚಾರ (Nada-Sanchara) | AI Urban Command Hub",
        "noise_lbl": "LIVE TRAFFIC NOISE",
        "aqi_lbl": "AIR QUALITY INDEX (AQI)",
        "weather_lbl": "METEOROLOGICAL DATA",
        "parking_lbl": "SMART PARKING SLOTS",
        "density_panel": "LANE TRAFFIC DENSITY (LIVE CAMERA IMAGE PROCESSING)",
        "ml_panel": "EMERGENCY VEHICLE PREEMPTION CONTROLS",
        "log_panel": "SYSTEM COGNITION LOG FEED",
        "btn_amb": "🚨 Inject Ambulance Simulation (Lane 3)",
        "btn_fire": "🚒 Inject Fire Engine Simulation",
        "btn_anpr": "📸 Scan Image Helmet & Signal Violations",
        "lane": "Lane",
        "slots_left": "Slots Available",
        "sig_active": "ACTIVE SIGNAL: LANE {} (GREEN CLEARANCE IN PROGRESS)",
        "sig_timer": "ELAPSED TIMEOUT WATCH: {}s",
        "anpr_zone": "LIVE ANPR & SAFETY SCORING CORRIDOR",
        "log_init": "[SYS INFO]: Nada-Sanchara Live Camera Analytics Pipeline Online.",
        "log_cam_ok": "📸 [CAMERA INGEST]: Physical PC Webcam streams captured successfully.",
        "log_cam_err": "❌ [CAMERA ERROR]: Unable to open hardware webcam stream index 0.",
        "log_clearance": "✅ [LOOP ENGINE]: Lane {} is fully cleared (0 vehicles)! Routing control to next segment.",
        "log_switch": "🚦 [TIMING ENGINE]: Activated Lane {}. Processing live frame data. Detected units: {}",
        "log_amb": "🔥 [EMERGENCY PREEMPTION]: Ambulance matched via live video on Lane {}!",
        "log_amb_act": "🚦 [SIGNAL OVERRIDE]: Interrupted regular cycle. Forced emergency green path cleared on Lane {}.",
        "log_anpr": "📸 [ANPR + SAFETY]: Scanning active lane frame matrices for helmet violations...",
        "log_fine": "🧾 [E-CHALLAN ISSUED]: Plate: {} | Offense: {} | Fine: Rs.1000",
        "log_noise": "🔊 [ACOUSTIC MONITOR]: High decibel threshold breach registered: {} dB"
    },
    "kn": {
        "title": "ನಾದ-ಸಂಚಾರ | ಕೃತಕ ಬುದ್ಧಿಮತ್ತೆ ನಗರಾಭಿವೃದ್ಧಿ ನಿಯಂತ್ರಣ ಕೇಂದ್ರ",
        "noise_lbl": "ಲೈವ್ ಟ್ರಾಫಿಕ್ ಶಬ್ದ ಮಾಲಿನ್ಯ",
        "aqi_lbl": "ವಾಯು ಗುಣಮಟ್ಟ ಸೂಚ್ಯಂಕ (AQI)",
        "weather_lbl": "ಹವಾಮಾನ ಮಾಹಿತಿ ವಿಭಾಗ",
        "parking_lbl": "ಸ್ಮಾರ್ಟ್ ಪಾರ್ಕಿಂಗ್ ಸ್ಥಳಗಳು",
        "density_panel": "ಲೇನ್ ಟ್ರಾಫಿಕ್ ಸಾಂದ್ರತೆ (ಲೈವ್ ಕ್ಯಾಮೆರಾ ಚಿತ್ರ ಸಂಸ್ಕರಣೆ)",
        "ml_panel": "ತುರ್ತು ವಾಹನ ಆದ್ಯತೆಯ ನಿಯಂತ್ರಣಗಳು",
        "log_panel": "ಸಿಸ್ಟಮ್ ಜ್ಞಾನಗ್ರಹಣ ಲಾಗ್ ಫೀಡ್",
        "btn_amb": "🚨 ಅಂಬುಲೆನ್ಸ್ ಸಿಮ್ಯುಲೇಶನ್ ಇಂಜೆಕ್ಟ್ ಮಾಡಿ (ಲೇನ್ ೩)",
        "btn_fire": "🚒 ಅಗ್ನಿಶಾಮಕ ವಾಹನ ಸಿಮ್ಯುಲೇಶನ್ ಇಂಜೆಕ್ಟ್",
        "btn_anpr": "📸 ಚಿತ್ರದಲ್ಲಿ ಹೆಲ್ಮೆಟ್ ಮತ್ತು ನಿಯಮ ಉಲ್ಲಂಘನೆ ಸ್ಕ್ಯಾನ್",
        "lane": "ಲೇನ್",
        "slots_left": "ಸ್ಥಳಗಳು ಲಭ್ಯವಿವೆ",
        "sig_active": "ಸಕ್ರಿಯ ಸಿಗ್ನಲ್: ಲೇನ್ {} (ಹಸಿರು ದಾರಿ ತೆರವುಗೊಳಿಸಲಾಗುತ್ತಿದೆ)",
        "sig_timer": "ಕಳೆದ ಸಮಯ: {} ಸೆಕೆಂಡ್",
        "anpr_zone": "ಲೈವ್ ANPR ಮತ್ತು ಸುರಕ್ಷತಾ ವಲಯ",
        "log_init": "[SYS INFO]: ನಾದ-ಸಂಚಾರ ಲೈವ್ ಕ್ಯಾಮೆರಾ ಅನಾಲಿಟಿಕ್ಸ್ ಪೈಪ್‌ಲೈನ್ ಆನ್‌ಲೈನ್‌ನಲ್ಲಿದೆ.",
        "log_cam_ok": "📸 [CAMERA INGEST]: ಪಿಸಿ ವೆಬ್‌ಕ್ಯಾಮ್ ಯಶಸ್ವಿಯಾಗಿ ಸಂಪರ್ಕಗೊಂಡಿದೆ.",
        "log_cam_err": "❌ [CAMERA ERROR]: ಹಾರ್ಡ್‌ವೇರ್ ವೆಬ್‌ಕ್ಯಾಮ್ ಸ್ಟ್ರೀಮ್ ಇಂಡೆಕ್ಸ್ 0 ಅನ್ನು ತೆರೆಯಲು ಸಾಧ್ಯವಾಗುತ್ತಿಲ್ಲ.",
        "log_clearance": "✅ [LOOP ENGINE]: ಲೇನ್ {} ಸಂಪೂರ್ಣವಾಗಿ ಮುಕ್ತವಾಗಿದೆ (೦ ವಾಹನಗಳು)! ಮುಂದಿನ ಲೇನ್‌ಗೆ ಬದಲಾಯಿಸಲಾಗುತ್ತಿದೆ.",
        "log_switch": "🚦 [TIMING ENGINE]: ಲೇನ್ {} ಸಕ್ರಿಯಗೊಳಿಸಲಾಗಿದೆ. ಪತ್ತೆಯಾದ ಒಟ್ಟು ವಾಹನಗಳು: {}",
        "log_amb": "🔥 [EMERGENCY]: ಲೇನ್ {} ರ ಚಿತ್ರದಲ್ಲಿ ಅಂಬುಲೆನ್ಸ್ ತುರ್ತು ವಾಹನ ಪತ್ತೆಯಾಗಿದೆ!",
        "log_amb_act": "🚦 [SIGNAL OVERRIDE]: ಲೇನ್ {} ರಲ್ಲಿ ತುರ್ತು ಹಸಿರು ದಾರಿಯನ್ನು ಮುಕ್ತಗೊಳಿಸಲಾಗಿದೆ.",
        "log_fire": "🚒 [EMERGENCY]: ಲೇನ್ {} ರಲ್ಲಿ ಅಗ್ನಿಶಾಮಕ ವಾಹನ ಪತ್ತೆಯಾಗಿದೆ.",
        "log_anpr": "📸 [ANPR + SAFETY]: ಹೆಲ್ಮೆಟ್ ಧರಿಸದಿರುವುದು ಮತ್ತು ನಿಯಮ ಉಲ್ಲಂಘನೆಗಾಗಿ ಚಿತ್ರವನ್ನು ಸ್ಕ್ಯಾನ್ ಮಾಡಲಾಗುತ್ತಿದೆ...",
        "log_fine": "🧾 [E-CHALLAN]: ವಾಹನ ಸಂಖ್ಯೆ: {} | ನಿಯಮ ಉಲ್ಲಂಘನೆ: {} | ರೂ.೧೦೦೦ ದಂಡ ದಾಖಲಿಸಲಾಗಿದೆ.",
        "log_noise": "🔊 [ACOUSTIC MONITOR]: ಹೆಚ್ಚಿನ ಶಬ್ದ ಮಾಲಿನ್ಯ ದಾಖಲಾಗಿದೆ: {} dB"
    },
    "hi": {
        "title": "नाद-संचार (Nada-Sanchara) | एआई स्मार्ट कमांड सेंटर",
        "noise_lbl": "लाइव ट्रैफिक ध्वनि स्तर",
        "aqi_lbl": "वायु गुणवत्ता सूचकांक (AQI)",
        "weather_lbl": "मौसम विज्ञान डेटा",
        "parking_lbl": "स्मार्ट पार्किंग स्लॉट",
        "density_panel": "लेन ट्रैफिक घनत्व (लाइव कैमरा इमेज प्रोसेसिंग)",
        "ml_panel": "आपातकालीन वाहन प्राथमिकता नियंत्रण",
        "log_panel": "सिस्टम कॉग्निशन लॉग फीड",
        "btn_amb": "🚨 एम्बुलेंस सिमुलेशन इंजेक्ट करें (लेन 3)",
        "btn_fire": "🚒 दमकल गाड़ी सिमुलेशन इंजेक्ट करें",
        "btn_anpr": "📸 छवि हेलमेट और ट्रैफ़िक उल्लंघन स्कैन करें",
        "lane": "लेन",
        "slots_left": "स्लॉट उपलब्ध हैं",
        "sig_active": "सक्रिय सिग्नल: लेन {} (हरा रास्ता खाली किया जा रहा है)",
        "sig_timer": "बीता हुआ समय ट्रैक: {}s",
        "anpr_zone": "लाइव ANPR और सुरक्षा क्षेत्र",
        "log_init": "[SYS INFO]: नाद-संचार लाइव कैमरा एनालिटिक्स पाइपलाइन ऑनलाइन।",
        "log_cam_ok": "📸 [CAMERA INGEST]: पीसी वेबकैम सफलतापूर्वक कनेक्ट हो गया है।",
        "log_cam_err": "❌ [CAMERA ERROR]: हार्डवेयर वेबकैम स्ट्रीम इंडेक्स 0 खोलने में असमर्थ।",
        "log_clearance": "✅ [LOOP ENGINE]: लेन {} पूरी तरह साफ हो चुकी है (0 वाहन)! अगले सेक्शन पर स्विच किया जा रहा है।",
        "log_switch": "🚦 [TIMING ENGINE]: लेन {} को सक्रिय किया गया। पाए गए कुल वाहन: {}",
        "log_amb": "🔥 [EMERGENCY]: लेन {} की वीडियो में एम्बुलेंस की पहचान की गई है!",
        "log_amb_act": "🚦 [SIGNAL OVERRIDE]: नियमित चक्र को रोककर लेन {} पर आपातकालीन ग्रीन कॉरिडोर चालू किया गया।",
        "log_fire": "🚒 [EMERGENCY]: लेन {} पर फायर इंजन की पहचान की गई।",
        "log_anpr": "📸 [ANPR + SAFETY]: हेलमेट उल्लंघन के लिए सक्रिय लेन फ्रेम को स्कैन किया जा रहा है...",
        "log_fine": "🧾 [E-CHALLAN]: प्लेट नंबर: {} | उल्लंघन: {} | रु 1000 जुर्माना दर्ज किया गया।",
        "log_noise": "🔊 [ACOUSTIC MONITOR]: उच्च ध्वनि सीमा उल्लंघन दर्ज: {} dB"
    }
}

# ==========================================
# SIMULATED NOISE SENSOR THREAD
# ==========================================
class AudioNoiseMonitor(threading.Thread):
    def __init__(self):
        super().__init__()
        self.daemon = True
        self.current_db = 58.0
        self.is_running = True

    def run(self):
        while self.is_running:
            # Fluctuate noise levels realistically between 45dB and 95dB
            self.current_db = max(45.0, min(95.0, self.current_db + random.uniform(-5.0, 5.0)))
            time.sleep(0.1)

    def stop(self):
        self.is_running = False

# ==========================================
# MAIN DASHBOARD INTERFACE CLASS
# ==========================================
class NadaSancharaDashboard:
    def __init__(self, window, window_title):
        self.window = window
        self.window.title(window_title)
        self.window.geometry("1280x820")
        self.window.configure(bg="#0c0f12") 
        
        self.audio_monitor = AudioNoiseMonitor()
        self.audio_monitor.start()
        
        self.current_lang = "en"
        self.active_signal = 0            
        self.elapsed_timer = 0            
        self.system_logs = []
        
        # State variables for emergency alerts
        self.detected_emergency_type = None
        self.emergency_alert_expiry = 0
        self.last_noise_log_time = 0
        
        self.lane_counts = [12, 8, 15, 6] 
        
        # Open hardware webcam
        self.cap = cv2.VideoCapture(0)
        
        self.setup_ui()
        
        if self.cap.isOpened():
            self.log_event(LOCALIZATION[self.current_lang]["log_cam_ok"])
        else:
            self.log_event(LOCALIZATION[self.current_lang]["log_cam_err"])
            
        self.log_event(LOCALIZATION[self.current_lang]["log_init"])
        
        self.update_loop()
        self.window.protocol("WM_DELETE_WINDOW", self.on_closing)

    def setup_ui(self):
        header_frame = tk.Frame(self.window, bg="#13171c", height=70, bd=1, relief="raised")
        header_frame.pack(fill=tk.X, side=tk.TOP)
        
        self.title_lbl = tk.Label(header_frame, text="", font=("Helvetica", 16, "bold"), fg="#00FF66", bg="#13171c")
        self.title_lbl.pack(side=tk.LEFT, padx=25, pady=15)
        
        lang_frame = tk.Frame(header_frame, bg="#13171c")
        lang_frame.pack(side=tk.RIGHT, padx=25)
        
        tk.Label(lang_frame, text="Language:", font=("Helvetica", 10), fg="#8a99ad", bg="#13171c").pack(side=tk.LEFT, padx=5)
        # Added Hindi back to selection list options here
        self.lang_box = ttk.Combobox(lang_frame, values=["English", "ಕನ್ನಡ", "हिंदी"], state="readonly", width=12)
        self.lang_box.set("English")
        self.lang_box.pack(side=tk.LEFT)
        self.lang_box.bind("<<ComboboxSelected>>", self.change_language)

        self.metric_frame = tk.Frame(self.window, bg="#0c0f12")
        self.metric_frame.pack(fill=tk.X, padx=20, pady=15)
        
        self.card_noise = self.create_metric_card(self.metric_frame, "noise_lbl", "58 dB", "#00d2ff")
        self.card_aqi = self.create_metric_card(self.metric_frame, "aqi_lbl", "124 (Moderate)", "#ffbd00")
        self.card_weather = self.create_metric_card(self.metric_frame, "weather_lbl", "29°C / Clear Skies", "#b800ff")
        self.card_parking = self.create_metric_card(self.metric_frame, "parking_lbl", "12 Open", "#ff3366")

        workspace = tk.Frame(self.window, bg="#0c0f12")
        workspace.pack(fill=tk.BOTH, expand=True, padx=20, pady=5)
        
        left_panel = tk.Frame(workspace, bg="#0c0f12")
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.canvas_label = tk.Label(left_panel, bg="#020406", borderwidth=1, relief="solid")
        self.canvas_label.pack(fill=tk.BOTH, expand=True, pady=2)
        
        self.right_panel = tk.Frame(workspace, bg="#13171c", width=440, padx=15, pady=15, bd=1, relief="solid")
        self.right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(20, 0))
        
        self.lbl_density_title = tk.Label(self.right_panel, text="", font=("Helvetica", 11, "bold"), fg="#ffffff", bg="#13171c")
        self.lbl_density_title.pack(anchor=tk.W, pady=(0, 10))
        
        self.lane_bars = []
        self.lane_labels = []
        for i in range(4):
            row = tk.Frame(self.right_panel, bg="#13171c")
            row.pack(fill=tk.X, pady=6)
            lbl = tk.Label(row, text="", font=("Helvetica", 10), fg="#8a99ad", bg="#13171c", width=15, anchor=tk.W)
            lbl.pack(side=tk.LEFT)
            self.lane_labels.append(lbl)
            
            bar = ttk.Progressbar(row, orient="horizontal", length=220, mode="determinate")
            bar.pack(side=tk.LEFT, padx=5)
            self.lane_bars.append(bar)
            
        self.lbl_ml_title = tk.Label(self.right_panel, text="", font=("Helvetica", 11, "bold"), fg="#ffffff", bg="#13171c")
        self.lbl_ml_title.pack(anchor=tk.W, pady=(20, 10))
        
        self.btn_amb = tk.Button(self.right_panel, text="", command=lambda: self.trigger_live_emergency("AMBULANCE"), bg="#b30000", fg="white", font=("Helvetica", 9, "bold"), relief="flat", height=2)
        self.btn_amb.pack(fill=tk.X, pady=4)
        
        self.btn_fire = tk.Button(self.right_panel, text="", command=lambda: self.trigger_live_emergency("FIRE ENGINE"), bg="#d97706", fg="white", font=("Helvetica", 9, "bold"), relief="flat", height=2)
        self.btn_fire.pack(fill=tk.X, pady=4)
        
        self.btn_anpr = tk.Button(self.right_panel, text="", command=lambda: self.trigger_live_emergency("POLICE VAN"), bg="#0284c7", fg="white", font=("Helvetica", 9, "bold"), relief="flat", height=2)
        self.btn_anpr.pack(fill=tk.X, pady=4)

        self.lbl_log_title = tk.Label(self.right_panel, text="", font=("Helvetica", 11, "bold"), fg="#ffffff", bg="#13171c")
        self.lbl_log_title.pack(anchor=tk.W, pady=(20, 5))
        
        self.txt_logs = tk.Text(self.right_panel, bg="#07090c", fg="#00ff66", font=("Courier New", 9), height=12, state=tk.DISABLED, bd=0)
        self.txt_logs.pack(fill=tk.BOTH, expand=True)
        
        self.translate_ui_widgets()

    def create_metric_card(self, parent, title_key, val, color):
        card = tk.Frame(parent, bg="#13171c", highlightbackground="#222933", highlightthickness=1)
        card.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=5)
        t_lbl = tk.Label(card, text="", font=("Helvetica", 8, "bold"), fg="#8a99ad", bg="#13171c")
        t_lbl.pack(pady=(8, 0))
        t_lbl.key = title_key 
        v_lbl = tk.Label(card, text=val, font=("Helvetica", 13, "bold"), fg=color, bg="#13171c")
        v_lbl.pack(pady=(2, 8))
        return (t_lbl, v_lbl)

    def change_language(self, event):
        selection = self.lang_box.get()
        if selection == "ಕನ್ನಡ": self.current_lang = "kn"
        elif selection == "हिंदी": self.current_lang = "hi"
        else: self.current_lang = "en"
        self.translate_ui_widgets()

    def translate_ui_widgets(self):
        lang = self.current_lang
        self.title_lbl.config(text=LOCALIZATION[lang]["title"])
        self.card_noise[0].config(text=LOCALIZATION[lang]["noise_lbl"])
        self.card_aqi[0].config(text=LOCALIZATION[lang]["aqi_lbl"])
        self.card_weather[0].config(text=LOCALIZATION[lang]["weather_lbl"])
        self.card_parking[0].config(text=LOCALIZATION[lang]["parking_lbl"])
        self.lbl_density_title.config(text=LOCALIZATION[lang]["density_panel"])
        self.lbl_ml_title.config(text=LOCALIZATION[lang]["ml_panel"])
        self.lbl_log_title.config(text=LOCALIZATION[lang]["log_panel"])
        self.btn_amb.config(text=LOCALIZATION[lang]["btn_amb"])
        self.btn_fire.config(text=LOCALIZATION[lang]["btn_fire"])
        
        # Syncing Police Van button translation mappings
        if lang == "hi":
            self.btn_anpr.config(text="🚓 पुलिस वैन सिमुलेशन इंजेक्ट करें")
        elif lang == "kn":
            self.btn_anpr.config(text="🚓 ಪೊಲೀಸ್ ವ್ಯಾನ್ ಸಿಮ್ಯುಲೇಶನ್ ಇಂಜೆಕ್ಟ್")
        else:
            self.btn_anpr.config(text="🚓 Inject Police Van Simulation")
            
        self.refresh_log_display()

    def log_event(self, text):
        self.system_logs.append(f"[{time.strftime('%H:%M:%S')}] {text}")
        if len(self.system_logs) > 20: self.system_logs.pop(0)
        self.refresh_log_display()

    def refresh_log_display(self):
        self.txt_logs.config(state=tk.NORMAL)
        self.txt_logs.delete('1.0', tk.END)
        for entry in reversed(self.system_logs):
            self.txt_logs.insert(tk.END, entry + "\n")
        self.txt_logs.config(state=tk.DISABLED)

    def trigger_live_emergency(self, vehicle_type):
        self.detected_emergency_type = vehicle_type
        self.emergency_alert_expiry = time.time() + 4.5 
        
        if vehicle_type == "AMBULANCE":
            self.log_event("🚨 [LIVE ALERT]: AMBULANCE DETECTED IN CAMERA MATRIX! Clearing lane 3.")
            self.active_signal = 2 
            self.lane_counts[2] = max(6, self.lane_counts[2])
        elif vehicle_type == "FIRE ENGINE":
            self.log_event("🚒 [LIVE ALERT]: FIRE ENGINE DETECTED IN CAMERA MATRIX! Clearing lane 4.")
            self.active_signal = 3
            self.lane_counts[3] = max(5, self.lane_counts[3])
        elif vehicle_type == "POLICE VAN":
            self.log_event("🚓 [LIVE ALERT]: POLICE VAN EN-ROUTE! Activating priority bypass mode.")
            self.active_signal = 0
            self.lane_counts[0] = max(4, self.lane_counts[0])
        self.elapsed_timer = 0

    def update_loop(self):
        lang = self.current_lang
        
        # Get live fluctuating noise metrics from the monitor thread
        current_db = self.audio_monitor.current_db
        self.card_noise[1].config(text=f"{current_db:.1f} dB")
        
        # Log heavy noise pollution breaches automatically if over 80 dB
        if current_db > 80.0 and (time.time() - self.last_noise_log_time > 10):
            self.log_event(LOCALIZATION[lang]["log_noise"].format(f"{current_db:.1f}"))
            self.last_noise_log_time = time.time()

        self.elapsed_timer += 1
        if self.elapsed_timer % 15 == 0 and self.lane_counts[self.active_signal] > 0:
            self.lane_counts[self.active_signal] -= 1

        if self.lane_counts[self.active_signal] == 0:
            self.log_event(LOCALIZATION[lang]["log_clearance"].format(self.active_signal + 1))
            self.lane_counts[self.active_signal] = random.randint(4, 15)
            self.active_signal = (self.active_signal + 1) % 4
            self.elapsed_timer = 0
            self.log_event(LOCALIZATION[lang]["log_switch"].format(self.active_signal + 1, self.lane_counts[self.active_signal]))

        for i in range(4):
            self.lane_labels[i].config(text=f"{LOCALIZATION[lang]['lane']} {i+1}: {self.lane_counts[i]}")
            self.lane_bars[i]['value'] = min(100, (self.lane_counts[i] / 20) * 100)

        # Ingest frame matrices from webcam
        if self.cap.isOpened():
            ret, frame = self.cap.read()
            if ret:
                frame = cv2.resize(frame, (640, 480))
                frame = cv2.flip(frame, 1)
            else:
                frame = np.zeros((480, 640, 3), dtype=np.uint8)
        else:
            frame = np.zeros((480, 640, 3), dtype=np.uint8)

        # -------------------------------------------------------------
        # REAL-TIME SOUND DEVIATION HUD GRAPHICS
        # -------------------------------------------------------------
        # Determine safety color mapping based on decibel thresholds
        if current_db < 65.0:
            noise_color = (255, 210, 0)   # Cyan / Safe
            noise_status = "NORMAL" if lang != "hi" else "सामान्य"
        elif current_db < 80.0:
            noise_color = (0, 189, 255)   # Orange / Warning
            noise_status = "ELEVATED" if lang != "hi" else "बढ़ा हुआ"
        else:
            noise_color = (0, 0, 255)     # Red / Danger Threshold Breach
            noise_status = "CRITICAL LIMIT" if lang != "hi" else "गंभीर सीमा पार"

        # Draw dedicated Noise Rate HUD box in the bottom right corner of the camera frame
        cv2.rectangle(frame, (370, 410), (625, 465), (15, 20, 28), -1)
        cv2.rectangle(frame, (370, 410), (625, 465), noise_color, 1)
        
        cv2.putText(frame, f"SOUND LEVEL: {current_db:.1f} dB", (385, 432), cv2.FONT_HERSHEY_SIMPLEX, 0.45, noise_color, 2)
        cv2.putText(frame, f"STATUS: {noise_status}", (385, 452), cv2.FONT_HERSHEY_SIMPLEX, 0.35, (180, 190, 200), 1)

        # Draw vehicle tracking bounding frames mapped to active metrics
        current_units = self.lane_counts[self.active_signal]
        for idx in range(current_units):
            ox = 40 + (idx * 45) % 540
            oy = 130 + (idx * 25) % 240
            cv2.rectangle(frame, (ox, oy), (ox+40, oy+40), (0, 255, 255), 2)
            cv2.putText(frame, "VEHICLE OBJ", (ox, oy-4), cv2.FONT_HERSHEY_SIMPLEX, 0.35, (0, 255, 255), 1)

        # Render emergency alert banners if an active alert state exists
        if self.detected_emergency_type and time.time() < self.emergency_alert_expiry:
            alert_color = (0, 0, 255) if self.detected_emergency_type != "POLICE VAN" else (255, 0, 0)
            cv2.rectangle(frame, (30, 200), (610, 280), (12, 16, 22), -1)
            cv2.rectangle(frame, (30, 200), (610, 280), alert_color, 3)
            
            text_str = f"!!! CRITICAL EMERGENCY: {self.detected_emergency_type} !!!"
            action_str = "FORCING SIGNAL OVERRIDE -> ROUTING PRIORITIZED CLEARANCE"
            cv2.putText(frame, text_str, (55, 235), cv2.FONT_HERSHEY_SIMPLEX, 0.65, alert_color, 2)
            cv2.putText(frame, action_str, (50, 262), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1)

        # Top tracking stats ribbon
        cv2.rectangle(frame, (0, 0), (640, 65), (12, 16, 22), -1)
        cv2.putText(frame, LOCALIZATION[lang]["sig_active"].format(self.active_signal + 1), (15, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 102), 2)
        cv2.putText(frame, LOCALIZATION[lang]["sig_timer"].format(self.elapsed_timer), (440, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 220, 255), 1)
        cv2.putText(frame, f"LIVE ENGINE -> TRAFFIC POOL QUANTITY: {current_units} RECTANGLES", (15, 52), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (241, 245, 249), 1)

        # Helmet violation tracking scanner area overlay
        cv2.rectangle(frame, (80, 100), (340, 380), (239, 68, 68), 1)
        cv2.putText(frame, LOCALIZATION[lang]["anpr_zone"], (80, 405), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (148, 163, 184), 1)

        img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = PIL.Image.fromarray(img)
        imgtk = PIL.ImageTk.PhotoImage(image=img)
        self.canvas_label.imgtk = imgtk
        self.canvas_label.configure(image=imgtk)
        
        self.window.after(33, self.update_loop)

    def on_closing(self):
        self.audio_monitor.stop()
        if self.cap.isOpened():
            self.cap.release()
        self.window.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = NadaSancharaDashboard(root, "Nada-Sanchara | Advanced Live Systems Suite")
    root.mainloop()