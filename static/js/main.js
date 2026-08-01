let recognition = null;
let lastReply = '';
let voiceVolume = 1;

const supportedLangs = new Set(['en', 'hi', 'te']);
const uiTranslations = {
    en: {
        workspace: 'Workspace',
        account: 'Account',
        nav_disease: 'Disease Detection',
        nav_crops: 'Crops',
        nav_fertilizers: 'Fertilizers',
        nav_calendar: 'Calendar',
        nav_bookmarks: 'Bookmarks',
        nav_settings: 'Settings',
        nav_logout: 'Logout',
        nav_login: 'Login',
        nav_register: 'Register',
        topbar_ops: 'Green operations',
        hero_tag: 'Smart Sustainable Agriculture',
        hero_desc: 'Trusted agri-tech intelligence for disease detection, crop planning, and reliable farm decisions.',
        chat_title: '🤖 KrishiVision Agronomy AI Assistant',
        chat_subtitle: 'Ask any question regarding crop care, pest management, fertilizers, or weather advisories.',
        chat_greeting: 'Hello farmer! How can I assist you with your crops today?',
        chat_placeholder: 'Ask about crop diseases, fertilizers, watering...',
        chat_send: 'Send',
        profile_title: 'Profile',
        profile_phone: 'Phone',
        profile_pref_lang: 'Preferred Language',
        profile_village: 'Village',
        profile_district: 'District',
        profile_state: 'State',
        profile_farm_size: 'Farm Size (acres)',
        profile_main_crops: 'Main Crops',
        profile_photo: 'Profile Photo',
        profile_save: 'Save Profile'
    },
    hi: {
        workspace: 'कार्यस्थान',
        account: 'अकाउंट',
        nav_disease: 'रोग पहचान',
        nav_crops: 'फसलें',
        nav_fertilizers: 'उर्वरक',
        nav_calendar: 'कैलेंडर',
        nav_bookmarks: 'बुकमार्क्स',
        nav_settings: 'सेटिंग्स',
        nav_logout: 'लॉगआउट',
        nav_login: 'लॉगिन',
        nav_register: 'रजिस्टर',
        topbar_ops: 'ग्रीन ऑपरेशन',
        hero_tag: 'स्मार्ट सतत कृषि',
        hero_desc: 'रोग पहचान, फसल योजना और विश्वसनीय कृषि निर्णयों के लिए भरोसेमंद एग्री-टेक इंटेलिजेंस।',
        chat_title: '🤖 कृषिविजन एग्रोनॉमी एआई सहायक',
        chat_subtitle: 'फसल देखभाल, कीट प्रबंधन, उर्वरक या मौसम सलाह के बारे में कोई भी प्रश्न पूछें।',
        chat_greeting: 'नमस्ते किसान! आज आपकी फसलों में मैं आपकी कैसे मदद कर सकता हूँ?',
        chat_placeholder: 'फसल रोग, उर्वरक, सिंचाई के बारे में पूछें...',
        chat_send: 'भेजें',
        profile_title: 'प्रोफाइल',
        profile_phone: 'फोन',
        profile_pref_lang: 'पसंदीदा भाषा',
        profile_village: 'गाँव',
        profile_district: 'जिला',
        profile_state: 'राज्य',
        profile_farm_size: 'खेत का आकार (एकड़)',
        profile_main_crops: 'मुख्य फसलें',
        profile_photo: 'प्रोफाइल फोटो',
        profile_save: 'प्रोफाइल सेव करें'
    },
    te: {
        workspace: 'ప్రత్యేక ప్రాంతం',
        account: 'ఖాతా',
        nav_disease: 'వ్యాధి గుర్తింపు',
        nav_crops: 'పంటలు',
        nav_fertilizers: 'ఎరువులు',
        nav_calendar: 'క్యాలెండర్',
        nav_bookmarks: 'బుక్‌మార్క్‌లు',
        nav_settings: 'సెట్టింగ్స్',
        nav_logout: 'లాగ్అవుట్',
        nav_login: 'లాగిన్',
        nav_register: 'రిజిస్టర్',
        topbar_ops: 'గ్రీన్ ఆపరేషన్స్',
        hero_tag: 'స్మార్ట్ సస్టెయినబుల్ వ్యవసాయం',
        hero_desc: 'వ్యాధి గుర్తింపు, పంట ప్రణాళిక మరియు విశ్వసనీయ వ్యవసాయ నిర్ణయాల కోసం విశ్వసనీయ అగ్రి-టెక్ ఇంటెలిజెన్స్।',
        chat_title: '🤖 కృషివిజన్ అగ్రోనమీ AI సహాయకం',
        chat_subtitle: 'పంట నిర్వహణ, తెగులు నియంత్రణ, ఎరువులు లేదా వాతావరణ సలహాల గురించి ఏదైనా ప్రశ్న అడగండి।',
        chat_greeting: 'నమస్కారం రైతు సోదరుడు! మీ పంటల గురించి నేను ఈరోజు ఎలా సహాయం చేయగలను?',
        chat_placeholder: 'పంట వ్యాధులు, ఎరువులు, నీటిపారుదల గురించి అడగండి...',
        chat_send: 'పంపండి',
        profile_title: 'ప్రొఫైల్',
        profile_phone: 'ఫోన్',
        profile_pref_lang: 'ఇష్టమైన భాష',
        profile_village: 'గ్రామం',
        profile_district: 'జిల్లా',
        profile_state: 'రాష్ట్రము',
        profile_farm_size: 'పొలం పరిమాణం (ఎకరాలు)',
        profile_main_crops: 'ప్రధాన పంటలు',
        profile_photo: 'ప్రొఫైల్ ఫోటో',
        profile_save: 'ప్రొఫైల్ సేవ్ చేయండి'
    }
};

function translateTextNode(key, lang, fallback) {
    if (window.krishiTranslations && window.krishiTranslations[lang] && window.krishiTranslations[lang][key]) {
        return window.krishiTranslations[lang][key];
    }
    if (uiTranslations[lang] && uiTranslations[lang][key]) {
        return uiTranslations[lang][key];
    }
    return fallback;
}

function applyLanguage(lang) {
    const langKey = supportedLangs.has(lang) ? lang : 'en';
    localStorage.setItem('krishivision-lang', langKey);
    document.documentElement.lang = langKey;

    const select = document.querySelector('#languageSelect');
    if (select) {
        select.value = langKey;
    }

    document.querySelectorAll('[data-i18n]').forEach((el) => {
        const key = el.getAttribute('data-i18n');
        const fallback = el.textContent.trim();
        const translatedText = translateTextNode(key, langKey, fallback);
        if (translatedText) {
            el.textContent = translatedText;
        }
    });

    document.querySelectorAll('[data-i18n-placeholder]').forEach((el) => {
        const key = el.getAttribute('data-i18n-placeholder');
        const fallback = el.getAttribute('placeholder') || '';
        const translatedText = translateTextNode(key, langKey, fallback);
        if (translatedText) {
            el.setAttribute('placeholder', translatedText);
        }
    });

    const formLangInputs = document.querySelectorAll('input[name="lang"], input[id="formLangInput"]');
    formLangInputs.forEach((input) => {
        input.value = langKey;
    });
}

function setLanguage(lang) {
    const langKey = supportedLangs.has(lang) ? lang : 'en';
    const url = new URL(window.location.href);
    url.searchParams.set('lang', langKey);
    window.location.href = url.toString();
}

document.addEventListener('DOMContentLoaded', () => {
    const navbarLinks = document.querySelectorAll('.nav-link');
    navbarLinks.forEach((link) => {
        const href = link.getAttribute('href');
        if (href && window.location.pathname.includes(href.replace('/', '')) && href !== '/') {
            link.classList.add('active');
            link.setAttribute('aria-current', 'page');
        } else if (window.location.pathname === '/' && href === '/') {
            link.classList.add('active');
            link.setAttribute('aria-current', 'page');
        }
    });

    const urlLang = new URLSearchParams(window.location.search).get('lang');
    const savedLang = urlLang || localStorage.getItem('krishivision-lang') || 'en';
    applyLanguage(savedLang);
});

function sendChatMessage() {
    const input = document.getElementById('chatInput');
    const windowEl = document.getElementById('chatWindow');
    if (!input || !windowEl) {
        return;
    }
    const message = input.value.trim();
    if (!message) {
        return;
    }
    const messageHtml = `<div class="message outgoing mb-3 text-end"><span class="badge bg-secondary">You</span><p class="mt-2 mb-0">${message}</p></div>`;
    windowEl.insertAdjacentHTML('beforeend', messageHtml);
    const replies = {
        en: 'I can help with crop disease guidance, irrigation, fertilizers, pesticides, and weather advice.',
        te: 'నేను పంట వ్యాధి మార్గదర్శకం, సాగునీరు, ఎరువులు, కీటకనాశకాలు మరియు వాతావరణ సలహాలలో సహాయం చేస్తాను.',
        hi: 'मैं फसल रोग मार्गदर्शन, सिंचाई, उर्वरक, कीटनाशक और मौसम सलाह में मदद कर सकता हूँ.'
    };
    const lang = localStorage.getItem('krishivision-lang') || 'en';
    lastReply = replies[lang] || replies.en;
    const replyHtml = `<div class="message incoming mb-3"><span class="badge bg-success">Bot</span><p class="mt-2 mb-0">${lastReply}</p></div>`;
    windowEl.insertAdjacentHTML('beforeend', replyHtml);
    input.value = '';
    windowEl.scrollTop = windowEl.scrollHeight;
}

function quickQuestion(question) {
    const input = document.getElementById('chatInput');
    if (input) {
        input.value = question;
        sendChatMessage();
    }
}

function clearChat() {
    const windowEl = document.getElementById('chatWindow');
    if (windowEl) {
        windowEl.innerHTML = '<div class="message incoming mb-3"><span class="badge bg-success">Bot</span><p class="mt-2 mb-0">Hello! I can help with crop care guidance and farming questions.</p></div>';
    }
}

function startVoiceAssistant() {
    if (!('webkitSpeechRecognition' in window)) {
        alert('Speech recognition is not supported in this browser.');
        return;
    }
    recognition = new webkitSpeechRecognition();
    recognition.lang = 'en-IN';
    recognition.onresult = function (event) {
        const transcript = event.results[0][0].transcript;
        const input = document.getElementById('chatInput');
        if (input) {
            input.value = transcript;
        }
        const utterance = new SpeechSynthesisUtterance(transcript || lastReply);
        utterance.volume = voiceVolume;
        speechSynthesis.speak(utterance);
    };
    recognition.start();
}

function stopVoiceAssistant() {
    if (recognition) {
        recognition.stop();
    }
}

function repeatLastReply() {
    if (lastReply) {
        const utterance = new SpeechSynthesisUtterance(lastReply);
        utterance.volume = voiceVolume;
        speechSynthesis.speak(utterance);
    }
}

function setVoiceVolume(value) {
    voiceVolume = Number(value);
}

let cameraStream = null;
let cameraCaptureInput = null;

function startCamera() {
    const container = document.getElementById('cameraContainer');
    const preview = document.getElementById('cameraPreview');
    const fileInput = document.querySelector('input[type="file"][name="image"]');
    if (!container || !preview || !fileInput) {
        return;
    }

    if (cameraStream) {
        container.classList.remove('d-none');
        return;
    }

    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
        alert('Camera access is not supported in this browser.');
        return;
    }

    cameraCaptureInput = fileInput;
    navigator.mediaDevices.getUserMedia({ video: true, audio: false }).then((stream) => {
        cameraStream = stream;
        preview.srcObject = stream;
        container.classList.remove('d-none');
    }).catch(() => {
        alert('Camera permission was denied or not available.');
    });
}

function stopCamera() {
    const container = document.getElementById('cameraContainer');
    const preview = document.getElementById('cameraPreview');
    if (cameraStream) {
        cameraStream.getTracks().forEach(track => track.stop());
        cameraStream = null;
    }
    if (preview) {
        preview.srcObject = null;
    }
    if (container) {
        container.classList.add('d-none');
    }
}

function captureFromCamera() {
    const preview = document.getElementById('cameraPreview');
    if (!preview || !cameraStream || !cameraCaptureInput) {
        return;
    }

    const canvas = document.createElement('canvas');
    canvas.width = preview.videoWidth || 640;
    canvas.height = preview.videoHeight || 480;
    const context = canvas.getContext('2d');
    context.drawImage(preview, 0, 0, canvas.width, canvas.height);

    canvas.toBlob((blob) => {
        if (!blob) {
            return;
        }
        const file = new File([blob], 'captured-image.png', { type: 'image/png' });
        const dataTransfer = new DataTransfer();
        dataTransfer.items.add(file);
        cameraCaptureInput.files = dataTransfer.files;
    }, 'image/png');
}

