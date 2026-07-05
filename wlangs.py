import cv2
import mediapipe as mp
import time
import numpy as np
import urllib.request
import os
from gtts import gTTS
from playsound import playsound
import tempfile
from PIL import ImageFont, ImageDraw, Image

# Initialize Mediapipe FaceMesh and drawing utilities
mp_face_mesh = mp.solutions.face_mesh
mp_drawing = mp.solutions.drawing_utils
face_mesh = mp_face_mesh.FaceMesh(min_detection_confidence=0.5, min_tracking_confidence=0.5)
drawing_spec = mp_drawing.DrawingSpec(thickness=1, circle_radius=1, color=(0, 255, 0))

# Language configuration
LANGUAGES = {
    "English": {"code": "en", "font": "NotoSans-Regular.ttf"},
    "Marathi": {"code": "mr", "font": r"C:\Users\Stesha\OneDrive\Desktop\opencvpython\myenv\fonts\NotoSansDevanagari-Regular.ttf"},
    "Hindi": {"code": "hi", "font": r"C:\Users\Stesha\OneDrive\Desktop\opencvpython\myenv\fonts\NotoSansDevanagari-Regular.ttf"},
    "Kannada": {"code": "kn", "font": r"C:\Users\Stesha\Downloads\Noto_Sans_Kannada\NotoSansKannada-VariableFont_wdth,wght.ttf"},
    "Tamil": {"code": "ta", "font": r"C:\Users\Stesha\Downloads\Noto_Sans_Devanagari,Noto_Sans_Tamil\Noto_Sans_Tamil\NotoSansTamil-VariableFont_wdth,wght.ttf"},
    "Telugu": {"code": "te", "font": r"C:\Users\Stesha\OneDrive\Desktop\opencvpython\myenv\fonts\Noto_Sans_Telugu\NotoSansTelugu-VariableFont_wdth,wght.ttf"},
    "Malayalam": {"code": "ml", "font": r"C:\Users\Stesha\OneDrive\Desktop\opencvpython\myenv\fonts\NotoSansMalayalam-VariableFont_wdth,wght.ttf"},
    "Punjabi": {"code": "pa", "font": r"C:\Users\Stesha\OneDrive\Desktop\opencvpython\myenv\fonts\NotoSerifGurmukhi-VariableFont_wght.ttf"},
    "Gujarati": {"code": "gu", "font": r"C:\Users\Stesha\OneDrive\Desktop\opencvpython\myenv\fonts\NotoSansGujarati-VariableFont_wdth,wght.ttf"},
    "Bengali": {"code": "bn", "font": r"C:\Users\Stesha\OneDrive\Desktop\opencvpython\myenv\fonts\NotoSansBengali-VariableFont_wdth,wght.ttf"}
}

# Initialize selected language
current_language = "English"
language_code = "en"
language_font = "NotoSans-Regular.ttf"

def speak(text):
    try:
        tts = gTTS(text=text, lang=language_code, slow=False)
        with tempfile.NamedTemporaryFile(delete=True) as fp:
            temp_file = f"{fp.name}.mp3"
            tts.save(temp_file)
            playsound(temp_file)
            os.remove(temp_file)
    except Exception as e:
        print(f"Error in TTS: {e}")

def put_text(image, text, position, font_size=20, color=(255, 255, 255)):
    try:
        font = ImageFont.truetype(language_font, font_size)
    except:
        font = ImageFont.load_default()
    
    img_pil = Image.fromarray(image)
    draw = ImageDraw.Draw(img_pil)
    draw.text(position, text, font=font, fill=color)
    return np.array(img_pil)

# Define the menu structure for all languages
menu = {
    "English": {
        "Water": ["Cold Water", "Warm Water", "Filtered Water", "Mineral Water"],
        "Food": ["Rice", "Bread", "Pasta", "Meat (Chicken, Beef, etc.)", "Vegetarian (Veggies, Tofu, etc.)"],
        "Basic": ["Diaper Change", "Oxygen Mask", "Bed Adjustments", "Washroom Assistance"],
        "Relax": ["Music", "TV", "Movie"],
        "Help": ["Please call the nurse", "Family", "Emergency"],
        "Medical": ["Call Doctor", "Medication"],
        "Communication": [
            "Hi, how are you?",
            "I am fine",
            "Leave me alone",
            "Stay with me",
            "I am OK",
            "Please help me",
            "I need water",
            "I feel sick",
            "I love you",
            "I am tired",
            "Fresh Air"
        ]
    },
    "Hindi": {
        "पानी": ["ठंडा पानी", "गर्म पानी", "फ़िल्टर्ड पानी", "मिनरल वाटर"],
        "भोजन": ["चावल", "रोटी", "पास्ता", "मांस (चिकन, बीफ, आदि)", "शाकाहारी (सब्जियां, टोफू, आदि)"],
        "बेसिक": ["डायपर बदलें", "ऑक्सीजन मास्क", "बेड एडजस्टमेंट", "शौचालय सहायता"],
        "आराम": ["संगीत", "टीवी", "फिल्म"],
        "मदद": ["नर्स को बुलाओ", "परिवार", "आपातकाल"],
        "चिकित्सा": ["डॉक्टर को बुलाओ", "दवाई"],
        "संचार": [
            "नमस्ते, आप कैसे हैं?",
            "मैं ठीक हूँ",
            "मुझे अकेला छोड़ दो",
            "मेरे साथ रहो",
            "मैं ठीक हूँ",
            "कृपया मेरी मदद करें",
            "मुझे पानी चाहिए",
            "मैं बीमार महसूस कर रहा हूँ",
            "मैं तुमसे प्यार करता हूँ",
            "मैं थक गया हूँ",
            "ताजी हवा"
        ]
    },
    "Marathi": {
        "पाणी": ["थंड पाणी", "गरम पाणी", "गाळलेले पाणी", "मिनरल वॉटर"],
        "अन्न": ["तांदूळ", "पोळी", "पास्ता", "मांस (चिकन, बीफ, इ.)", "शाकाहारी (भाज्या, टोफू, इ.)"],
        "मूलभूत": ["डायपर बदला", "ऑक्सिजन मास्क", "बेड समायोजन", "स्नानगृह सहाय्य"],
        "विश्रांती": ["संगीत", "टीव्ही", "चित्रपट"],
        "मदत": ["नर्सला बोलवा", "कुटुंब", "आणीबाणी"],
        "वैद्यकीय": ["डॉक्टरांना बोलवा", "औषध"],
        "संवाद": [
            "नमस्कार, तुम्ही कसे आहात?",
            "मी ठीक आहे",
            "मला एकटे सोडा",
            "माझ्यासोबत रहा",
            "मी ठीक आहे",
            "कृपया मला मदत करा",
            "मला पाणी हवे आहे",
            "मला आजारी वाटत आहे",
            "मी तुमच्यावर प्रेम करतो",
            "मी थकलो आहे",
            "शुद्ध हवा"
        ]
    },

    "Kannada": {
        "ನೀರು": ["ತಂಪಾದ ನೀರು", "ಬೆಚ್ಚಗಿನ ನೀರು", "ಫಿಲ್ಟರ್ ಮಾಡಿದ ನೀರು", "ಖನಿಜ ನೀರು"],
        "ಆಹಾರ": ["ಅಕ್ಕಿ", "ರೊಟ್ಟಿ", "ಪಾಸ್ತಾ", "ಮಾಂಸ (ಕೋಳಿ, ಗೋಮಾಂಸ, ಇತ್ಯಾದಿ)", "ಶಾಕಾಹಾರಿ (ತರಕಾರಿಗಳು, ಟೋಫು, ಇತ್ಯಾದಿ)"],
        "ಮೂಲಭೂತ": ["ಡೈಪರ್ ಬದಲಾವಣೆ", "ಆಮ್ಲಜನಕ ಮುಖವಾಡ", "ಮಂಚ ಸರಿಹೊಂದಿಸುವಿಕೆ", "ಶೌಚಾಲಯ ಸಹಾಯ"],
        "ವಿಶ್ರಾಂತಿ": ["ಸಂಗೀತ", "ಟಿವಿ", "ಚಲನಚಿತ್ರ"],
        "ಸಹಾಯ": ["ನರ್ಸ್ ಅವರನ್ನು ಕರೆ ಮಾಡಿ", "ಕುಟುಂಬ", "ಅತ್ಯಾಹಿತ"],
        "ವೈದ್ಯಕೀಯ": ["ವೈದ್ಯರನ್ನು ಕರೆ ಮಾಡಿ", "ಮದ್ದು"],
        "ಸಂವಹನ": [
            "ನಮಸ್ಕಾರ, ನೀವು ಹೇಗಿದ್ದೀರಿ?",
            "ನಾನು ಚೆನ್ನಾಗಿದ್ದೇನೆ",
            "ನನ್ನನ್ನು ಒಂಟಿಯಾಗಿ ಬಿಡಿ",
            "ನನ್ನೊಂದಿಗೆ ಇರಿ",
            "ನಾನು ಚೆನ್ನಾಗಿದ್ದೇನೆ",
            "ದಯವಿಟ್ಟು ನನಗೆ ಸಹಾಯ ಮಾಡಿ",
            "ನನಗೆ ನೀರು ಬೇಕು",
            "ನನಗೆ ಅನಾರೋಗ್ಯ ಅನಿಸುತ್ತಿದೆ",
            "ನಾನು ನಿನ್ನನ್ನು ಪ್ರೀತಿಸುತ್ತೇನೆ",
            "ನಾನು ದಣಿದಿದ್ದೇನೆ",
            "ತಾಜಾ ಗಾಳಿ"
        ]
    },
    "Tamil": {
        "தண்ணீர்": ["குளிர்ந்த தண்ணீர்", "சூடான தண்ணீர்", "வடிகட்டிய தண்ணீர்", "கனிம நீர்"],
        "உணவு": ["அரிசி", "ரொட்டி", "பாஸ்தா", "இறைச்சி (சிக்கன், மாட்டிறைச்சி, முதலியன)", "சைவ (காய்கறிகள், டோஃபு, முதலியன)"],
        "அடிப்படை": ["டயப்பர் மாற்றம்", "ஆக்ஸிஜன் மாஸ்க்", "படுக்கை சரிசெய்தல்", "கழிப்பறை உதவி"],
        "ஓய்வு": ["இசை", "டிவி", "திரைப்படம்"],
        "உதவி": ["நர்ஸை அழைக்கவும்", "குடும்பம்", "அவசரம்"],
        "மருத்துவ": ["டாக்டரை அழைக்கவும்", "மருந்து"],
        "தொடர்பு": [
            "வணக்கம், நீங்கள் எப்படி இருக்கிறீர்கள்?",
            "நான் நன்றாக இருக்கிறேன்",
            "என்னை தனியாக விடுங்கள்",
            "என்னுடன் இருங்கள்",
            "நான் நன்றாக இருக்கிறேன்",
            "தயவு செய்து எனக்கு உதவுங்கள்",
            "எனக்கு தண்ணீர் வேண்டும்",
            "நான் உடல்நிலை சரியில்லாது உணர்கிறேன்",
            "நான் உன்னை காதலிக்கிறேன்",
            "நான் களைப்பாக இருக்கிறேன்",
            "தூய்மையான காற்று"
        ]
    },
    "Telugu": {
        "నీరు": ["చల్లని నీరు", "వేడి నీరు", "ఫిల్టర్ చేసిన నీరు", "మినరల్ వాటర్"],
        "ఆహారం": ["బియ్యం", "రొట్టె", "పాస్తా", "మాంసం (చికెన్, బీఫ్, మొదలైనవి)", "శాఖాహారి (కూరగాయలు, టోఫు, మొదలైనవి)"],
        "ప్రాథమిక": ["డైపర్ మార్పు", "ఆక్సిజన్ మాస్క్", "బెడ్ సర్దుబాటు", "టాయిలెట్ సహాయం"],
        "విశ్రాంతి": ["సంగీతం", "టీవీ", "సినిమా"],
        "సహాయం": ["నర్సును పిలవండి", "కుటుంబం", "అత్యవసర"],
        "వైద్య": ["డాక్టర్ను పిలవండి", "మందు"],
        "కమ్యూనికేషన్": [
            "హలో, మీరు ఎలా ఉన్నారు?",
            "నేను బాగున్నాను",
            "నన్ను ఒంటరిగా వదిలేయండి",
            "నాతో ఉండండి",
            "నేను బాగున్నాను",
            "దయచేసి నాకు సహాయం చేయండి",
            "నాకు నీళ్లు కావాలి",
            "నాకు అనారోగ్యంగా ఉంది",
            "నేను నిన్ను ప్రేమిస్తున్నాను",
            "నేను అలసిపోయాను",
            "తాజా గాలి"
        ]
    },
    "Malayalam": {
        "വെള്ളം": ["തണുത്ത വെള്ളം", "ചൂടുവെള്ളം", "ഫിൽട്ടർ ചെയ്ത വെള്ളം", "ധാതുജലം"],
        "ഭക്ഷണം": ["അരി", "റൊട്ടി", "പാസ്ത", "മാംസം (ചിക്കൻ, ബീഫ്, മുതലായവ)", "വെജിറ്റേറിയൻ (പച്ചക്കറികൾ, ടോഫു, മുതലായവ)"],
        "അടിസ്ഥാന": ["ഡയപ്പർ മാറ്റം", "ഓക്സിജൻ മാസ്ക്", "ബെഡ് ക്രമീകരണം", "ടോയ്ലറ്റ് സഹായം"],
        "വിശ്രമം": ["സംഗീതം", "ടിവി", "സിനിമ"],
        "സഹായം": ["നഴ്സിനെ വിളിക്കുക", "കുടുംബം", "അടിയന്തിര"],
        "മെഡിക്കൽ": ["ഡോക്ടറെ വിളിക്കുക", "മരുന്ന്"],
        "ആശയവിനിമയം": [
            "ഹലോ, നിങ്ങൾക്ക് എങ്ങനെയുണ്ട്?",
            "ഞാൻ നന്നായിരിക്കുന്നു",
            "എന്നെ ഒറ്റയ്ക്ക് വിടുക",
            "എന്നോടൊപ്പം ഇരിക്കുക",
            "ഞാൻ നന്നായിരിക്കുന്നു",
            "ദയവായി എന്നെ സഹായിക്കുക",
            "എനിക്ക് വെള്ളം വേണം",
            "എനിക്ക് അസുഖം തോന്നുന്നു",
            "ഞാൻ നിന്നെ സ്നേഹിക്കുന്നു",
            "ഞാൻ ക്ഷീണിതനാണ്",
            "ശുദ്ധമായ വായു"
        ]
    },
    "Punjabi": {
        "ਪਾਣੀ": ["ਠੰਡਾ ਪਾਣੀ", "ਗਰਮ ਪਾਣੀ", "ਫਿਲਟਰ ਕੀਤਾ ਪਾਣੀ", "ਮਿਨਰਲ ਵਾਟਰ"],
        "ਖਾਣਾ": ["ਚਾਵਲ", "ਰੋਟੀ", "ਪਾਸਤਾ", "ਮਾਸ (ਚਿਕਨ, ਬੀਫ, ਆਦਿ)", "ਸ਼ਾਕਾਹਾਰੀ (ਸਬਜ਼ੀਆਂ, ਟੋਫੂ, ਆਦਿ)"],
        "ਬੇਸਿਕ": ["ਡਾਇਪਰ ਬਦਲੋ", "ਆਕਸੀਜਨ ਮਾਸਕ", "ਬੈਡ ਅਡਜਸਟਮੈਂਟ", "ਟਾਇਲਟ ਸਹਾਇਤਾ"],
        "ਆਰਾਮ": ["ਸੰਗੀਤ", "ਟੀਵੀ", "ਫਿਲਮ"],
        "ਮਦਦ": ["ਨਰਸ ਨੂੰ ਬੁਲਾਓ", "ਪਰਿਵਾਰ", "ਐਮਰਜੈਂਸੀ"],
        "ਮੈਡੀਕਲ": ["ਡਾਕਟਰ ਨੂੰ ਬੁਲਾਓ", "ਦਵਾਈ"],
        "ਸੰਚਾਰ": [
            "ਹੈਲੋ, ਤੁਸੀਂ ਕਿਵੇਂ ਹੋ?",
            "ਮੈਂ ਠੀਕ ਹਾਂ",
            "ਮੈਨੂੰ ਇਕੱਲੇ ਛੱਡ ਦਿਓ",
            "ਮੇਰੇ ਨਾਲ ਰਹੋ",
            "ਮੈਂ ਠੀਕ ਹਾਂ",
            "ਕਿਰਪਾ ਕਰਕੇ ਮੇਰੀ ਮਦਦ ਕਰੋ",
            "ਮੈਨੂੰ ਪਾਣੀ ਚਾਹੀਦਾ ਹੈ",
            "ਮੈਂ ਬਿਮਾਰ ਮਹਿਸੂਸ ਕਰ ਰਿਹਾ ਹਾਂ",
            "ਮੈਂ ਤੁਹਾਨੂੰ ਪਿਆਰ ਕਰਦਾ ਹਾਂ",
            "ਮੈਂ ਥੱਕ ਗਿਆ ਹਾਂ",
            "ਤਾਜ਼ੀ ਹਵਾ"
        ]
    },
    "Gujarati": {
        "પાણી": ["ઠંડુ પાણી", "ગરમ પાણી", "ફિલ્ટર કરેલું પાણી", "મિનરલ વોટર"],
        "ખોરાક": ["ચોખા", "રોટલી", "પાસ્તા", "માંસ (ચિકન, બીફ, વગેરે)", "શાકાહારી (શાકભાજી, ટોફુ, વગેરે)"],
        "મૂળભૂત": ["ડાયપર બદલો", "ઓક્સિજન માસ્ક", "બેડ સમાયોજન", "શૌચાલય સહાય"],
        "વિશ્રામ": ["સંગીત", "ટીવી", "ફિલ્મ"],
        "મદદ": ["નર્સને બોલાવો", "પરિવાર", "અત્યાહિત"],
        "મેડિકલ": ["ડોક્ટરને બોલાવો", "દવા"],
        "સંચાર": [
            "હેલો, તમે કેમ છો?",
            "હું ઠીક છું",
            "મને એકલો છોડી દો",
            "મારી સાથે રહો",
            "હું ઠીક છું",
            "કૃપા કરીને મને મદદ કરો",
            "મને પાણી જોઈએ છે",
            "મને બીમાર લાગે છે",
            "હું તને પ્રેમ કરું છું",
            "હું થાકી ગયો છું",
            "તાજી હવા"
        ]
    },
    "Bengali": {
        "জল": ["ঠান্ডা জল", "গরম জল", "ফিল্টার করা জল", "মিনারেল ওয়াটার"],
        "খাবার": ["ভাত", "রুটি", "পাস্তা", "মাংস (চিকেন, গরু, ইত্যাদি)", "শাকাহারী (সবজি, টফু, ইত্যাদি)"],
        "বেসিক": ["ডায়াপার পরিবর্তন", "অক্সিজেন মাস্ক", "বিছানা সমন্বয়", "টয়লেট সহায়তা"],
        "বিশ্রাম": ["সঙ্গীত", "টিভি", "সিনেমা"],
        "সাহায্য": ["নার্সকে ডাকুন", "পরিবার", "জরুরী"],
        "মেডিকেল": ["ডাক্তার ডাকুন", "ওষুধ"],
        "যোগাযোগ": [
            "হ্যালো, আপনি কেমন আছেন?",
            "আমি ভাল আছি",
            "আমাকে একা থাকতে দিন",
            "আমার সাথে থাকুন",
            "আমি ভাল আছি",
            "দয়া করে আমাকে সাহায্য করুন",
            "আমার জল দরকার",
            "আমি অসুস্থ বোধ করছি",
            "আমি তোমাকে ভালোবাসি",
            "আমি ক্লান্ত",
            "তাজা বাতাস"
        ]
    }
}

# Initialize variables
main_menu = list(menu[current_language].keys())
sub_menu = []
is_in_submenu = False
main_selected_index = 0
sub_selected_index = 0
blink_time = time.time()
is_selecting = False
current_screen = "home"
current_mouse_pos = (0, 0)
show_language_dropdown = False
language_selected_index = 0

# New variables for blink cooldown
selection_cooldown = 0.5
COOLDOWN_DURATION = 1.5
BLINK_THRESHOLD = 0.2
SELECTION_HOLD_TIME = 1.0

# Blink detection functions (same as before)
def detect_blink(landmarks):
    left_eye = [33, 160, 158, 133, 153, 144]
    right_eye = [362, 385, 387, 263, 373, 380]
    
    left_ratio = eye_aspect_ratio(landmarks, left_eye)
    right_ratio = eye_aspect_ratio(landmarks, right_eye)
    
    avg_ratio = (left_ratio + right_ratio) / 2
    return avg_ratio < BLINK_THRESHOLD

def eye_aspect_ratio(landmarks, eye_points):
    p1, p2, p3, p4, p5, p6 = [landmarks[i] for i in eye_points]
    vertical1 = np.linalg.norm(np.array(p2) - np.array(p6))
    vertical2 = np.linalg.norm(np.array(p3) - np.array(p5))
    horizontal = np.linalg.norm(np.array(p1) - np.array(p4))
    return (vertical1 + vertical2) / (2.0 * horizontal)

def load_background_image():
    bg_url = "https://www.medix-care.com/wp-content/uploads/2020/01/Bytec-252-1024x683-1.jpg"
    bg_path = "lispic.jpg"
    
    if not os.path.exists(bg_path):
        try:
            urllib.request.urlretrieve(bg_url, bg_path)
        except:
            print("Couldn't download background image, using solid color")
    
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

home_screen, button_pos, button_size = create_home_screen()

def mouse_callback(event, x, y, flags, param):
    global current_screen, current_mouse_pos, show_language_dropdown, language_selected_index
    
    current_mouse_pos = (x, y)
    
    if event == cv2.EVENT_LBUTTONDOWN:
        if (button_pos[0] <= x <= button_pos[0] + button_size[0] and
            button_pos[1] <= y <= button_pos[1] + button_size[1]):
            show_language_dropdown = True
            language_selected_index = 0
        elif show_language_dropdown:
            # Check if clicked on a language option
            lang_options = list(LANGUAGES.keys())
            lang_y_start = button_pos[1] + button_size[1] + 10
            lang_item_height = 30
            
            for i, lang in enumerate(lang_options):
                lang_y = lang_y_start + i * lang_item_height
                if (button_pos[0] <= x <= button_pos[0] + button_size[0] and
                    lang_y <= y <= lang_y + lang_item_height):
                    select_language(lang)
                    show_language_dropdown = False
                    current_screen = "communication"
                    break

def select_language(lang):
    global current_language, language_code, language_font, main_menu
    current_language = lang
    language_code = LANGUAGES[lang]["code"]
    language_font = LANGUAGES[lang]["font"]
    main_menu = list(menu[current_language].keys())
    speak(f"BLINKTALK communication system activated in {lang}. Please blink to navigate.")

# Create window and set mouse callback
cv2.namedWindow("BLINKTALK Communication", cv2.WINDOW_NORMAL)
cv2.resizeWindow("BLINKTALK Communication", 800, 600)
cv2.setMouseCallback("BLINKTALK Communication", mouse_callback)

# Start Webcam
cap = cv2.VideoCapture(0)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    
    frame = cv2.flip(frame, 1)
    
    if current_screen == "home":
        display_frame = home_screen.copy()
        
        # Highlight button on hover
        if (button_pos[0] <= current_mouse_pos[0] <= button_pos[0] + button_size[0] and
            button_pos[1] <= current_mouse_pos[1] <= button_pos[1] + button_size[1]):
            overlay = display_frame.copy()
            cv2.rectangle(overlay, 
                         (button_pos[0], button_pos[1]), 
                         (button_pos[0] + button_size[0], button_pos[1] + button_size[1]), 
                         (50, 230, 100), -1)
            cv2.addWeighted(overlay, 0.5, display_frame, 0.5, 0, display_frame)
        
        # Show language dropdown if active
        if show_language_dropdown:
            lang_options = list(LANGUAGES.keys())
            lang_y_start = button_pos[1] + button_size[1] + 10
            lang_item_height = 30
            
            # Draw dropdown background
            cv2.rectangle(display_frame,
                         (button_pos[0], lang_y_start),
                         (button_pos[0] + button_size[0], lang_y_start + len(lang_options) * lang_item_height),
                         (240, 240, 240), -1)
            cv2.rectangle(display_frame,
                         (button_pos[0], lang_y_start),
                         (button_pos[0] + button_size[0], lang_y_start + len(lang_options) * lang_item_height),
                         (0, 180, 60), 2)
            
            # Draw language options
            for i, lang in enumerate(lang_options):
                lang_y = lang_y_start + i * lang_item_height
                color = (0, 150, 0) if i == language_selected_index else (0, 0, 0)
                
                # Use PIL to draw text with custom font if needed
                display_frame = put_text(
                    display_frame, 
                    lang, 
                    (button_pos[0] + 20, lang_y + 20),
                    font_size=20,
                    color=color
                )
        
        cv2.imshow("BLINKTALK Communication", display_frame)
    
    elif current_screen == "communication":
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_mesh.process(rgb_frame)
        
        current_time = time.time()
        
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
                
                if current_time > selection_cooldown:
                    if detect_blink(landmarks):
                        if not is_selecting:
                            blink_time = current_time
                            is_selecting = True
                        elif current_time - blink_time > SELECTION_HOLD_TIME:
                            if is_in_submenu:
                                selected_option = sub_menu[sub_selected_index]
                                speak(selected_option)
                                
                                if selected_option == "Back":
                                    is_in_submenu = False
                                else:
                                    speak(selected_option)
                                
                                selection_cooldown = current_time + COOLDOWN_DURATION
                                is_selecting = False
                            else:
                                selected_option = main_menu[main_selected_index]
                                speak(selected_option)
                                sub_menu = menu[current_language][selected_option] + ["Back"]
                                is_in_submenu = True
                                sub_selected_index = 0
                                selection_cooldown = current_time + COOLDOWN_DURATION
                                is_selecting = False
                    else:
                        if is_selecting:
                            if current_time - blink_time < SELECTION_HOLD_TIME:
                                if is_in_submenu:
                                    sub_selected_index = (sub_selected_index + 1) % len(sub_menu)
                                else:
                                    main_selected_index = (main_selected_index + 1) % len(main_menu)
                            is_selecting = False
        
        display_menu = sub_menu if is_in_submenu else main_menu
        selected_index = sub_selected_index if is_in_submenu else main_selected_index
        
        menu_bg = np.zeros_like(frame)
        cv2.rectangle(menu_bg, (0, 0), (400, frame.shape[0]), (240, 240, 240), -1)
        frame = cv2.addWeighted(frame, 0.7, menu_bg, 0.3, 0)
        
        title = "Select an option (blink to choose):"
        cv2.putText(frame, title, (50, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
        
        if current_time < selection_cooldown:
            cooldown_text = f"Processing... {int(selection_cooldown - current_time)}s"
            cv2.putText(frame, cooldown_text, (50, frame.shape[0] - 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        
        for i, option in enumerate(display_menu):
            color = (0, 150, 0) if i == selected_index else (0, 0, 0)
            frame = put_text(frame, option, (50, 80 + i * 40), font_size=30, color=color)
        
        cv2.imshow("BLINKTALK Communication", frame)
    
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('h') and current_screen == "communication":
        current_screen = "home"
    elif key == ord('l') and current_screen == "home":
        show_language_dropdown = not show_language_dropdown

cap.release()
cv2.destroyAllWindows()