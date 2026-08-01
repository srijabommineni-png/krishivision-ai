import os
from flask import Blueprint, render_template, request, jsonify, redirect, url_for
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from ai_engine import predict_disease
from weather_service import get_weather_intelligence
from smart_farming import recommend_crops, recommend_fertilizer
from models import db, User

main_bp = Blueprint('main', __name__)

@main_bp.before_request
def enforce_login_guard():
    public_endpoints = {'main.login', 'main.register', 'main.signup', 'static'}
    if request.endpoint in public_endpoints:
        return None
    if not current_user.is_authenticated:
        return redirect(url_for('main.login', next=request.path))

TRANSLATIONS = {
    "en": { 
        "nav_home": "Home", "nav_chatbot": "AI Chatbot", "nav_weather": "Weather", "nav_dashboard": "Dashboard", "nav_history": "History", "nav_centers": "Nearby Centers",
        "home_heading": "🌿 AI Crop Disease Detection & Advisory",
        "home_desc": "Upload a clear photo of an infected crop leaf to get instant pathology reports, AI confidence scores, and expert pesticide treatments tailored for healthier yields.",
        "crop_label": "🌱 Enter Crop Name (e.g., Tomato, Rice, Potato, Cotton, Mango):",
        "crop_placeholder": "Type crop name here...",
        "leaf_label": "📸 Upload Leaf Image:",
        "btn_detect": "Detect Disease & Recommendations",
        
        # Weather Page Translations
        "weather_title": "🌤️ Weather & Irrigation Intelligence Dashboard",
        "weather_subtitle": "Live telemetry, soil nutrient risks, and smart water volume calculators for your location.",
        "telemetry_heading": "📍 Location Telemetry:",
        "rain_heading": "🌧️ Rain & Crop Status",
        "advisory_heading": "💡 Meteorological Advisory",
        "soil_heading": "🌱 Soil Nutrient & Leaching Risk",
        "irrigation_heading": "💧 Smart Irrigation & Water Volume Calculator",

        "dash_title": "Agricultural Intelligence Dashboard",
        "dash_subtitle": "Real-time regional telemetry, market intelligence, and crop health analytics.",
        "market_heading": "📈 Live Mandi Market Intelligence",
        "crop_heading": "🌾 Regional Crop Health & Analytics",
        "crop": "Crop Name", "price": "Average Market Price", "trend": "Market Trend",
        "status_label": "Overall Regional Status", "status_val": "Normal growth phase across primary districts."
    },
    "hi": { 
        "nav_home": "होम", "nav_chatbot": "AI चैटबॉट", "nav_weather": "मौसम", "nav_dashboard": "डैशबोर्ड", "nav_history": "इतिहास", "nav_centers": "निकटतम केंद्र",
        "home_heading": "🌿 एआई फसल रोग पहचान और सलाह",
        "home_desc": "स्वस्थ उपज के लिए तुरंत पैथोलॉजी रिपोर्ट, एआई कॉन्फिडेंस स्कोर और विशेषज्ञ कीटनाशक उपचार प्राप्त करने के लिए संक्रमित फसल की पत्ती की स्पष्ट तस्वीर अपलोड करें।",
        "crop_label": "🌱 फसल का नाम दर्ज करें (जैसे, टमाटर, चावल, आलू, कपास, आम):",
        "crop_placeholder": "यहाँ फसल का नाम टाइप करें...",
        "leaf_label": "📸 पत्ती की तस्वीर अपलोड करें:",
        "btn_detect": "रोग और सिफारिशें पहचानें",
        
        # Weather Page Translations
        "weather_title": "🌤️ मौसम और सिंचाई बुद्धिमत्ता डैशबोर्ड",
        "weather_subtitle": "आपके स्थान के लिए लाइव टेलीमेट्री, मिट्टी के पोषक तत्वों के जोखिम और स्मार्ट सिंचाई जल मात्रा कैलकुलेटर।",
        "telemetry_heading": "📍 स्थान टेलीमेट्री:",
        "rain_heading": "🌧️ वर्षा और फसल की स्थिति",
        "advisory_heading": "💡 मौसम संबंधी सलाह",
        "soil_heading": "🌱 मिट्टी के पोषक तत्व और लीचिंग जोखिम",
        "irrigation_heading": "💧 स्मार्ट सिंचाई और पानी की मात्रा कैलकुलेटर",

        "dash_title": "कृषि बुद्धिमत्ता डैशबोर्ड",
        "dash_subtitle": "वास्तविक समय क्षेत्रीय टेलीमेट्री, बाजार बुद्धिमत्ता और फसल स्वास्थ्य विश्लेषण।",
        "market_heading": "📈 लाइव मंडी बाजार मूल्य",
        "crop_heading": "🌾 क्षेत्रीय फसल स्वास्थ्य और विश्लेषण",
        "crop": "फसल का नाम", "price": "औसत बाजार मूल्य", "trend": "बाजार रुख",
        "status_label": "समग्र क्षेत्रीय स्थिति", "status_val": "प्राथमिक जिलों में सामान्य विकास चरण।"
    },
    "te": { 
        "nav_home": "హోమ్", "nav_chatbot": "AI చాట్‌బాట్", "nav_weather": "వాతావరణం", "nav_dashboard": "డాష్‌బోర్డ్", "nav_history": "చరిత్ర", "nav_centers": "సమీప కేంద్రాలు",
        "home_heading": "🌿 AI పంట వ్యాధి గుర్తింపు & సలహా",
        "home_desc": "మెరుగైన దిగుబడి కోసం తక్షణ పాథాలజీ నివేదికలు, AI విశ్వసనీయత స్కోర్లు మరియు నిపుణుల పురుగుమందుల చికిత్సలను పొందడానికి సోకిన పంట ఆకు యొక్క స్పష్టమైన ఫోటోను అప్‌లోడ్ చేయండి.",
        "crop_label": "🌱 పంట పేరును నమోదు చేయండి (ఉదా., టమోటా, వరి, బంగాళాదుంప, పత్తి, మామిడి):",
        "crop_placeholder": "ఇక్కడ పంట పేరును టైప్ చేయండి...",
        "leaf_label": "📸 ఆకు ఫోటోను అప్‌లోడ్ చేయండి:",
        "btn_detect": "వ్యాధి & సిఫార్సులను గుర్తించండి",
        
        # Weather Page Translations
        "weather_title": "🌤️ వాతావరణం & నీటిపారుదల ఇంటెలిజెన్స్ డాష్‌బోర్డ్",
        "weather_subtitle": "మీ ప్రాంతం కోసం ప్రత్యక్ష టెలిమెట్రీ, నేల పోషకాల నష్టాలు మరియు స్మార్ట్ నీటిపారుదల కాలిక్యులేటర్.",
        "telemetry_heading": "📍 స్థాన టెలిమెట్రీ:",
        "rain_heading": "🌧️ వర్షం & పంట స్థితి",
        "advisory_heading": "💡 వాతావరణ సలహా",
        "soil_heading": "🌱 నేల పోషకాల & లీచింగ్ ప్రమాదం",
        "irrigation_heading": "💧 స్మార్ట్ నీటిపారుదల & నీటి పరిమాణ కాలిక్యులేటర్",

        "dash_title": "వ్యవసాయ ఇంటెలిజెన్స్ డాష్‌బోర్డ్",
        "dash_subtitle": "నిజ-సమయ ప్రాంతీయ టెలిమెట్రీ, మార్కెట్ ఇంటెలిజెన్స్ మరియు పంట ఆరోగ్య విశ్లేషణ.",
        "market_heading": "📈 ప్రత్యక్ష మార్కెట్ ధరలు",
        "crop_heading": "🌾 ప్రాంతీయ పంట ఆరోగ్యం & విశ్లేషణ",
        "crop": "పంట పేరు", "price": "సగటు మార్కెట్ ధర", "trend": "మార్కెట్ ధోరణి",
        "status_label": "మొత్తం ప్రాంతీయ స్థితి", "status_val": "ప్రాథమిక జిల్లాలలో సాధారణ వృద్ధి దశ."
    }
}

@main_bp.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    lang = request.args.get('lang', 'en')
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for('main.home', lang=lang))
        else:
            error = "Invalid username or password!"
            
    return render_template('login.html', error=error, translations=TRANSLATIONS, current_lang=lang)

@main_bp.route('/signup', methods=['GET', 'POST'])
def signup():
    error = None
    lang = request.args.get('lang', 'en')
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email', f"{username}@krishivision.com")
        password = request.form.get('password')
        
        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            error = "Username already exists!"
        else:
            hashed_pw = generate_password_hash(password, method='scrypt')
            new_user = User(username=username, email=email, password_hash=hashed_pw)
            db.session.add(new_user)
            db.session.commit()
            login_user(new_user)
            return redirect(url_for('main.home', lang=lang))
            
    return render_template('register.html', error=error, translations=TRANSLATIONS, current_lang=lang)

@main_bp.route('/register', methods=['GET', 'POST'])
def register():
    return signup()

@main_bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.login'))

@main_bp.route('/', methods=['GET', 'POST'])
@main_bp.route('/home', methods=['GET', 'POST'])
@login_required
def home():
    result = None
    selected_lang = request.form.get('lang') or request.args.get('lang', 'en')
    
    if request.method == 'POST':
        crop_name = request.form.get('crop_name', 'Tomato')
        file = request.files.get('file')
        
        if file and file.filename != '':
            upload_folder = 'static/uploads'
            os.makedirs(upload_folder, exist_ok=True)
            file_path = os.path.join(upload_folder, file.filename)
            file.save(file_path)
            
            result = predict_disease(file_path, crop_name, lang=selected_lang)
            
    return render_template('home.html', result=result, current_lang=selected_lang, translations=TRANSLATIONS)

@main_bp.route('/disease-detection', methods=['GET', 'POST'])
@login_required
def disease_detection():
    return home()

@main_bp.route('/weather')
@login_required
def weather():
    city = request.args.get('city', 'Bidralli')
    lat = request.args.get('lat')
    lon = request.args.get('lon')
    lang = request.args.get('lang', 'en')
    weather_data = get_weather_intelligence(city=city, lat=lat, lon=lon, lang=lang)
    return render_template('weather.html', weather=weather_data, translations=TRANSLATIONS, current_lang=lang, current_city=city)

@main_bp.route('/dashboard')
@login_required
def dashboard():
    city = request.args.get('city', 'Bidralli')
    lang = request.args.get('lang', 'en')
    weather_data = get_weather_intelligence(city=city, lang=lang)
    return render_template('dashboard.html', weather=weather_data, translations=TRANSLATIONS, current_lang=lang, current_city=city)

@main_bp.route('/chatbot', methods=['GET', 'POST'])
@login_required
def chatbot():
    if request.method == 'POST':
        user_msg = request.form.get('message', '').lower()
        lang = request.form.get('lang', 'en')
        
        chat_responses = {
            "en": {
                "pest": "For pest and disease control, apply recommended fungicides like Mancozeb or upload a leaf photo on the Home page for precise pesticide treatments.",
                "water": "Check the Weather page for real-time irrigation water volume recommendations and live telemetry data tailored to your district.",
                "fertilizer": "For optimal growth, apply a balanced NPK fertilizer split across vegetative and flowering stages. Avoid over-application of nitrogen.",
                "price": "Local Mandi market prices fluctuate daily based on arrivals. Visit the Dashboard page to view live regional pricing trends.",
                "hello": "Hello farmer! How can I assist you with your crops, weather, or market prices today?",
                "default": f"Regarding your query about '{user_msg}': Ensure proper field drainage, monitor weekly for stress symptoms, and check our Home scan tool."
            },
            "hi": {
                "pest": "कीट और रोग नियंत्रण के लिए, मैंकोजेब जैसे अनुशंसित कवकनाशक का प्रयोग करें या सटीक उपचार के लिए होम पेज पर पत्ती की तस्वीर अपलोड करें।",
                "water": "अपने जिले के लिए वास्तविक समय की सिंचाई और मौसम संबंधी जानकारी प्राप्त करने के लिए मौसम (Weather) पृष्ठ की जाँच करें।",
                "fertilizer": "इष्टतम विकास के लिए, संतुलित NPK उर्वरक का उपयोग करें। नाइट्रोजन के अत्यधिक प्रयोग से बचें।",
                "price": "स्थानीय मंडी के भाव आवक के आधार पर बदलते रहते हैं। लाइव क्षेत्रीय बाजार की जानकारी देखने के लिए डैशबोर्ड पृष्ठ पर जाएं।",
                "hello": "नमस्ते किसान भाई! आज मैं आपकी फसलों या मौसम के बारे में कैसे सहायता कर सकता हूँ?",
                "default": f"आपके प्रश्न '{user_msg}' के संबंध में: उचित खेत जल निकासी सुनिश्चित करें और हमारे होम स्कैन टूल की जाँच करें।"
            },
            "te": {
                "pest": "తెగుళ్ళు మరియు పురుగుల నివారణకు, మాంకోజెబ్ వంటి శిలీంద్ర నాశకాలను ఉపయోగించండి లేదా ఖచ్చితమైన చికిత్స కోసం హోమ్ పేజీలో ఆకు ఫోటోను అప్‌లోడ్ చేయండి.",
                "water": "మీ జిల్లాకు అనుగుణంగా రియల్ టైమ్ నీటిపారుదల సిఫార్సులు మరియు ప్రత్యక్ష డేటా కోసం వాతావరణ (Weather) పేజీని తనిఖీ చేయండి.",
                "fertilizer": "మెరుగైన దిగుబడి కోసం సమతుల్య NPK ఎరువులను వాడండి. నత్రజనిని అధికంగా వాడకండి.",
                "price": "స్థానిక మార్కెట్ ధరలు మారుతుంటాయి. ప్రత్యక్ష మార్కెట్ ధరల కోసం డాష్‌బోర్డ్ పేజీని సందర్శించండి.",
                "hello": "నమస్కారం రైతు సోదరుడా! ఈరోజు మీ పంటలు లేదా వాతావరణం గురించి నేను మీకు ఎలా సహాయపడగలను?",
                "default": f"మీ ప్రశ్న '{user_msg}' గురించి: సరైన పొలంలో నీటి పారుదల ఉండేలా చూసుకోండి మరియు హోమ్ స్క్రీన్ టూల్‌ను ఉపయోగించండి."
            }
        }

        current_dict = chat_responses.get(lang, chat_responses["en"])
        
        if "pest" in user_msg or "disease" in user_msg or "blight" in user_msg or "कीट" in user_msg or "తెగులు" in user_msg:
            response_text = current_dict["pest"]
        elif "water" in user_msg or "irrigation" in user_msg or "rain" in user_msg or "पानी" in user_msg or "నీరు" in user_msg:
            response_text = current_dict["water"]
        elif "fertilizer" in user_msg or "urea" in user_msg or "nutrient" in user_msg or "उर्वरक" in user_msg or "ఎరువులు" in user_msg:
            response_text = current_dict["fertilizer"]
        elif "price" in user_msg or "market" in user_msg or "mandi" in user_msg or "बाजार" in user_msg or "మార్కెట్" in user_msg:
            response_text = current_dict["price"]
        elif "hello" in user_msg or "hi" in user_msg or "hey" in user_msg or "नमस्ते" in user_msg or "నమస్కారం" in user_msg:
            response_text = current_dict["hello"]
        else:
            response_text = current_dict["default"]
            
        return jsonify({"reply": response_text})
        
    return render_template('chatbot.html', translations=TRANSLATIONS, current_lang=request.args.get('lang', 'en'))

@main_bp.route('/calendar')
@login_required
def calendar():
    return render_template('calendar.html', translations=TRANSLATIONS, current_lang=request.args.get('lang', 'en'))

@main_bp.route('/recommend', methods=['GET', 'POST'])
@main_bp.route('/crop-recommendation', methods=['GET', 'POST'])
@login_required
def crop_recommendation():
    recommendation = None
    current_lang = request.form.get('lang') or request.args.get('lang', 'en')

    if request.method == 'POST':
        recommendation = recommend_crops(
            temperature=float(request.form.get('temperature', 28.0)),
            humidity=float(request.form.get('humidity', 70)),
            rainfall=float(request.form.get('rainfall', 20)),
            soil_moisture=float(request.form.get('soil_moisture', 40)),
            season=request.form.get('season'),
            previous_crop_history=request.form.get('previous_crop_history'),
            farm_size=float(request.form.get('farm_size', 1.0)),
        )

    return render_template(
        'crop_recommendation.html',
        recommendation=recommendation,
        translations=TRANSLATIONS,
        current_lang=current_lang,
    )

@main_bp.route('/fertilizers', methods=['GET', 'POST'])
@main_bp.route('/fertilizer-recommendation', methods=['GET', 'POST'])
@login_required
def fertilizer_recommendation():
    recommendation = None
    current_lang = request.form.get('lang') or request.args.get('lang', 'en')

    if request.method == 'POST':
        recommendation = recommend_fertilizer(
            detected_crop=request.form.get('detected_crop', 'Wheat'),
            detected_disease=request.form.get('detected_disease'),
            growth_stage=request.form.get('growth_stage', 'Vegetative'),
            temperature=float(request.form.get('temperature', 28.0)),
            humidity=float(request.form.get('humidity', 70)),
        )

    return render_template(
        'fertilizer_recommendation.html',
        recommendation=recommendation,
        translations=TRANSLATIONS,
        current_lang=current_lang,
    )

@main_bp.route('/history')
@login_required
def history():
    return render_template('history.html', translations=TRANSLATIONS, current_lang=request.args.get('lang', 'en'))

# Fixed Routes for Centers to completely prevent 404 errors
@main_bp.route('/agriculture-centers')
@main_bp.route('/centers')
@main_bp.route('/nearby-centers')
@login_required
def agriculture_centers():
    return render_template('centers.html', translations=TRANSLATIONS, current_lang=request.args.get('lang', 'en'))

@main_bp.route('/alias-nearby')
@login_required
def nearby_centers():
    return agriculture_centers()

@main_bp.route('/alias-centers')
@login_required
def centers():
    return agriculture_centers()

@main_bp.route('/profile')
@login_required
def profile():
    return render_template('profile.html', translations=TRANSLATIONS, current_lang=request.args.get('lang', 'en'))

@main_bp.route('/bookmarks')
@login_required
def bookmarks():
    return render_template('bookmarks.html', translations=TRANSLATIONS, current_lang=request.args.get('lang', 'en'))

@main_bp.route('/settings')
@login_required
def settings():
    return render_template('settings.html', translations=TRANSLATIONS, current_lang=request.args.get('lang', 'en'))

@main_bp.route('/switch-language/<lang>')
def switch_language(lang):
    return redirect(request.referrer or url_for('main.home', lang=lang))