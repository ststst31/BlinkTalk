import cv2
import mediapipe as mp
import pyttsx3
import time
import numpy as np
import urllib.request
import os
import smtplib
from email.message import EmailMessage

# ===== GMAIL NOTIFICATION SETUP =====
EMAIL_SENDER = "r8070752@gmail.com"  # Your Gmail address
EMAIL_PASSWORD = "qwsdelfmfxtqychz"  # From Google App Passwords
EMAIL_RECIPIENT = "rachelpillai06@gmail.com"  # Recipient email

def send_email_alert(selected_option):
    """Send detailed emergency email notification with patient's specific request"""
    try:
        # Create customized message based on selection
        request_details = {
            "Emergency": "Immediate help needed!",
            "Call Doctor": "Requesting doctor immediately",
            "Please call the nurse": "Asking for nurse assistance",
            "Cold Water": "Patient is requesting cold water",
            "Warm Water": "Patient is requesting warm water",
            "Oxygen Mask": "Patient needs oxygen mask adjustment",
            "Medication": "Patient is requesting medication",
           
        }.get(selected_option, f"Patient needs: {selected_option}")

        msg = EmailMessage()
        msg['Subject'] = f"🚨 BLINKTALK Alert: {selected_option}"
        msg['From'] = EMAIL_SENDER
        msg['To'] = EMAIL_RECIPIENT
        
        body = f"""
        BLINKTALK PATIENT REQUEST
        -------------------------
        SPECIFIC NEED: {request_details}
        Time: {time.strftime("%Y-%m-%d %H:%M:%S")}
        Urgency: {'HIGH' if selected_option in ['Emergency', 'Call Doctor'] else 'Normal'}
        """
        msg.set_content(body)

        # Try both SSL and TLS connections
        try:
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
                server.login(EMAIL_SENDER, EMAIL_PASSWORD)
                server.send_message(msg)
        except:
            with smtplib.SMTP('smtp.gmail.com', 587) as server:
                server.starttls()
                server.login(EMAIL_SENDER, EMAIL_PASSWORD)
                server.send_message(msg)
        
        print(f"Email sent: {selected_option}")
        return True
        
    except Exception as e:
        print(f"Email failed: {str(e)}")
        return False

# ===== MAIN BLINKTALK SYSTEM =====
# Initialize Mediapipe FaceMesh
mp_face_mesh = mp.solutions.face_mesh
mp_drawing = mp.solutions.drawing_utils
face_mesh = mp_face_mesh.FaceMesh(min_detection_confidence=0.5, min_tracking_confidence=0.5)
drawing_spec = mp_drawing.DrawingSpec(thickness=1, circle_radius=1, color=(0, 255, 0))

# Initialize Text-to-Speech
engine = pyttsx3.init()
engine.setProperty('volume', 1.0)
engine.setProperty('rate', 150)

# Try to set a deeper voice if available
voices = engine.getProperty('voices')
if len(voices) > 1:
    engine.setProperty('voice', voices[1].id)

def speak(text):
    try:
        engine.stop()
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"Speech error: {e}")

# Menu Structure
menu = {
    "Water": ["Cold Water", "Warm Water", "Filtered Water", "Mineral Water"],
    "Food": ["Rice", "Bread", "Pasta", "Meat", "Vegetarian"],
    "Basic": ["Diaper Change", "Oxygen Mask", "Bed Adjustments", "Washroom"],
    "Relax": ["Music", "TV", "Movie"],
    "Help": ["Please call the nurse", "Family", "Emergency"],
    "Medical": ["Call Doctor", "Medication"],
    "Communication": ["Hi, how are you?", "I am fine", "Please help me", "I feel sick"]
}

# Initialize variables
main_menu = list(menu.keys())
sub_menu = []
is_in_submenu = False
main_selected_index = 0
sub_selected_index = 0
blink_time = time.time()
is_selecting = False
current_screen = "home"
current_mouse_pos = (0, 0)

# Blink detection functions
def detect_blink(landmarks):
    left_eye = [33, 160, 158, 133, 153, 144]
    right_eye = [362, 385, 387, 263, 373, 380]
    
    left_ratio = eye_aspect_ratio(landmarks, left_eye)
    right_ratio = eye_aspect_ratio(landmarks, right_eye)
    
    avg_ratio = (left_ratio + right_ratio) / 2
    return avg_ratio < 0.2

def eye_aspect_ratio(landmarks, eye_points):
    p1, p2, p3, p4, p5, p6 = [landmarks[i] for i in eye_points]
    vertical1 = np.linalg.norm(np.array(p2) - np.array(p6))
    vertical2 = np.linalg.norm(np.array(p3) - np.array(p5))
    horizontal = np.linalg.norm(np.array(p1) - np.array(p4))
    return (vertical1 + vertical2) / (2.0 * horizontal)

def load_background_image():
    bg_url = "https://img.freepik.com/free-photo/doctor-with-stethoscope-hands-hospital-background_1423-1.jpg"
    bg_path = "assets\doctor_patient_bg.jpg"
    
    if not os.path.exists(bg_path):
        try:
            urllib.request.urlretrieve(bg_url, bg_path)
        except:
            print("Couldn't download background image")
    
    bg_image = cv2.imread(bg_path)
    if bg_image is None:
        bg_image = np.zeros((600, 800, 3), dtype=np.uint8)
        bg_image[:] = (240, 240, 240)
    else:
        bg_image = cv2.resize(bg_image, (800, 600))
        bg_image = cv2.GaussianBlur(bg_image, (25, 25), 0)
        bg_image = cv2.addWeighted(bg_image, 0.6, np.zeros_like(bg_image), 0.4, 0)
    
    return bg_image

def create_home_screen():
    home_screen = load_background_image()
    overlay = np.zeros_like(home_screen)
    overlay[:] = (0, 0, 0)
    home_screen = cv2.addWeighted(home_screen, 0.85, overlay, 0.15, 0)
    
    center_x = home_screen.shape[1] // 2
    start_y = 100
    spacing = 50
    
    # HELLO! text
    hello_text = "HELLO!"
    hello_size = cv2.getTextSize(hello_text, cv2.FONT_HERSHEY_COMPLEX, 1.8, 4)[0]
    cv2.putText(home_screen, hello_text, (center_x - hello_size[0]//2 + 3, start_y + 3), 
                cv2.FONT_HERSHEY_COMPLEX, 1.8, (0, 0, 0), 4, cv2.LINE_AA)
    cv2.putText(home_screen, hello_text, (center_x - hello_size[0]//2, start_y), 
                cv2.FONT_HERSHEY_COMPLEX, 1.8, (255, 255, 200), 4, cv2.LINE_AA)
    
    # Welcome text
    welcome_text = "Welcome to BLINKTALK!"
    welcome_size = cv2.getTextSize(welcome_text, cv2.FONT_HERSHEY_SIMPLEX, 1.1, 3)[0]
    cv2.putText(home_screen, welcome_text, (center_x - welcome_size[0]//2 + 2, start_y + spacing + 2), 
                cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 0, 0), 3, cv2.LINE_AA)
    cv2.putText(home_screen, welcome_text, (center_x - welcome_size[0]//2, start_y + spacing), 
                cv2.FONT_HERSHEY_SIMPLEX, 1.1, (255, 255, 255), 3, cv2.LINE_AA)
    
    # Description text
    description = [
        "We help patients with quadriplegia",
        "and LIS syndrome communicate",
        "using their eye blinks"
    ]
    for i, line in enumerate(description):
        text_size = cv2.getTextSize(line, cv2.FONT_HERSHEY_SIMPLEX, 0.8, 2)[0]
        cv2.putText(home_screen, line, (center_x - text_size[0]//2 + 1, start_y + spacing*2 + i*35 + 1), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2, cv2.LINE_AA)
        cv2.putText(home_screen, line, (center_x - text_size[0]//2, start_y + spacing*2 + i*35), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2, cv2.LINE_AA)
    
    # Let's Communicate! button
    button_text = "Let's Communicate!"
    button_text_size = cv2.getTextSize(button_text, cv2.FONT_HERSHEY_SIMPLEX, 0.9, 3)[0]
    button_width = button_text_size[0] + 80
    button_height = button_text_size[1] + 50
    button_pos = (center_x - button_width//2, start_y + spacing*5)
    button_size = (button_width, button_height)
    
    shadow_offset = 5
    cv2.rectangle(home_screen, 
                 (button_pos[0] + shadow_offset, button_pos[1] + shadow_offset), 
                 (button_pos[0]+button_width + shadow_offset, button_pos[1]+button_height + shadow_offset), 
                 (0, 50, 0), -1)
    cv2.rectangle(home_screen, button_pos, (button_pos[0]+button_width, button_pos[1]+button_height), 
                 (0, 180, 60), -1)
    cv2.rectangle(home_screen, button_pos, (button_pos[0]+button_width, button_pos[1]+button_height), 
                 (255, 255, 255), 2)
    
    text_x = center_x - button_text_size[0]//2
    text_y = button_pos[1] + button_height//2 + button_text_size[1]//2
    
    cv2.putText(home_screen, button_text, 
                (text_x + 2, text_y + 2), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 0), 3, cv2.LINE_AA)
    cv2.putText(home_screen, button_text, 
                (text_x, text_y), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 3, cv2.LINE_AA)
    
    # Footer text
    footer_text = "Created by BLINKTALK Team"
    footer_size = cv2.getTextSize(footer_text, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 1)[0]
    cv2.putText(home_screen, footer_text, (center_x - footer_size[0]//2 + 1, start_y + spacing*7 + 1), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1, cv2.LINE_AA)
    cv2.putText(home_screen, footer_text, (center_x - footer_size[0]//2, start_y + spacing*7), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 200), 1, cv2.LINE_AA)
    
    return home_screen, button_pos, button_size

# Create home screen
home_screen, button_pos, button_size = create_home_screen()

def mouse_callback(event, x, y, flags, param):
    global current_screen, current_mouse_pos
    current_mouse_pos = (x, y)
    if event == cv2.EVENT_LBUTTONDOWN:
        if (button_pos[0] <= x <= button_pos[0] + button_size[0] and
            button_pos[1] <= y <= button_pos[1] + button_size[1]):
            current_screen = "communication"
            speak("BLINKTALK communication system activated. Please blink to navigate.")

# Create window
cv2.namedWindow("BLINKTALK Communication", cv2.WINDOW_NORMAL)
cv2.resizeWindow("BLINKTALK Communication", 800, 600)
cv2.setMouseCallback("BLINKTALK Communication", mouse_callback)

# Start webcam
cap = cv2.VideoCapture(0)

# Initial test
print("=== Running initial email test ===")
if send_email_alert("System Test"):
    print("Email test successful! Starting BLINKTALK...")
else:
    print("Email test failed. Check credentials before continuing.")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    
    frame = cv2.flip(frame, 1)
    
    if current_screen == "home":
        display_frame = home_screen.copy()
        
        if (button_pos[0] <= current_mouse_pos[0] <= button_pos[0] + button_size[0] and
            button_pos[1] <= current_mouse_pos[1] <= button_pos[1] + button_size[1]):
            overlay = display_frame.copy()
            cv2.rectangle(overlay, 
                         (button_pos[0], button_pos[1]), 
                         (button_pos[0] + button_size[0], button_pos[1] + button_size[1]), 
                         (50, 230, 100), -1)
            cv2.addWeighted(overlay, 0.5, display_frame, 0.5, 0, display_frame)
        
        cv2.imshow("BLINKTALK Communication", display_frame)
    
    elif current_screen == "communication":
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_mesh.process(rgb_frame)
        
        if results.multi_face_landmarks:
            for face_landmarks in results.multi_face_landmarks:
                mp_drawing.draw_landmarks(
                    image=frame,
                    landmark_list=face_landmarks,
                    connections=mp_face_mesh.FACEMESH_TESSELATION,
                    landmark_drawing_spec=None,
                    connection_drawing_spec=drawing_spec)
                
                landmarks = {i: (landmark.x * frame.shape[1], landmark.y * frame.shape[0]) 
                             for i, landmark in enumerate(face_landmarks.landmark)}
                
                if detect_blink(landmarks):
                    if not is_selecting:
                        blink_time = time.time()
                        is_selecting = True
                    elif time.time() - blink_time > 1:
                        if is_in_submenu:
                            selected_option = sub_menu[sub_selected_index]
                            speak(selected_option)
                            
                            # Send email for ALL selections (not just emergencies)
                            if send_email_alert(selected_option):
                                speak("Notification sent")
                            else:
                                speak("Failed to send notification")
                            
                            if selected_option == "Back":
                                is_in_submenu = False
                            else:
                                speak(selected_option)
                        else:
                            selected_option = main_menu[main_selected_index]
                            speak(selected_option)
                            sub_menu = menu[selected_option] + ["Back"]
                            is_in_submenu = True
                            sub_selected_index = 0
                        is_selecting = False
                else:
                    if is_selecting:
                        if time.time() - blink_time < 1:
                            if is_in_submenu:
                                sub_selected_index = (sub_selected_index + 1) % len(sub_menu)
                            else:
                                main_selected_index = (main_selected_index + 1) % len(main_menu)
                        is_selecting = False
        
        # Display menu
        display_menu = sub_menu if is_in_submenu else main_menu
        selected_index = sub_selected_index if is_in_submenu else main_selected_index
        
        menu_bg = np.zeros_like(frame)
        cv2.rectangle(menu_bg, (0, 0), (400, frame.shape[0]), (240, 240, 240), -1)
        frame = cv2.addWeighted(frame, 0.7, menu_bg, 0.3, 0)
        
        title = "Select an option (blink to choose):"
        cv2.putText(frame, title, (50, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
        
        for i, option in enumerate(display_menu):
            color = (0, 150, 0) if i == selected_index else (0, 0, 0)
            cv2.putText(frame, option, (50, 80 + i * 40), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
        
        cv2.imshow("BLINKTALK Communication", frame)
    
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('h') and current_screen == "communication":
        current_screen = "home"

cap.release()
cv2.destroyAllWindows()
