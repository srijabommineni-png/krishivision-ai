CHAT_RESPONSES = {
    "en": {
        "default": "I can help with crop diseases, irrigation, fertilizers, pesticides, weather advice, and government schemes.",
        "disease": "For disease-related questions, upload a leaf image and I can suggest likely issues and treatment steps.",
        "water": "Check soil moisture before irrigating. Water early in the morning and avoid overwatering.",
        "fertilizer": "Use balanced fertilizer based on crop stage and soil test results.",
        "pesticide": "Use pesticides only after confirming the disease and follow the safety instructions.",
        "weather": "Watch the forecast for heavy rain or heat stress and adjust irrigation accordingly.",
        "scheme": "Ask your local agriculture office or visit the government agriculture portal for current schemes.",
        "organic": "Organic options include neem spray, compost, and crop rotation.",
    },
    "te": {
        "default": "నేను పంట వ్యాధులు, సాగునీరు, ఎరువులు, కీటకనాశకాలు, వాతావరణ సలహాలు మరియు ప్రభుత్వ పథకాలలో సహాయం చేస్తాను.",
        "disease": "వ్యాధి ప్రశ్నలకు, పత్రము చిత్రాన్ని అప్‌లోడ్ చేయండి మరియు నేను సాధ్యమైన సమస్యలు మరియు చికిత్స దశలను సూచిస్తాను.",
        "water": "సాగునీరు పెంచముందు మట్టి తేమను తనిఖీ చేయండి. తెల్లవారి సమయంలో నీరు పెట్టండి మరియు అధిక నీరు పెట్ట వద్దు.",
        "fertilizer": "పంట దశ మరియు మట్టి పరీక్ష ఆధారంగా సమతుల్య ఎరువును ఉపయోగించండి.",
        "pesticide": "వ్యాధి నిర్ధారణ తర్వాత మాత్రమే కీటకనాశకాలను ఉపయోగించి, భద్రతా సూచనలను పాటించండి.",
        "weather": "భారీ వర్షం లేదా వేడిమి కోసం వాతావరణ సూచనలను పరిశీలించి సాగునీరు సర్దుబాటు చేయండి.",
        "scheme": "ప్రస్తుత పథకాల కోసం స్థానిక వ్యవసాయ కార్యాలయం లేదా ప్రభుత్వ వ్యవసాయ పోర్టల్‌ను సంప్రదించండి.",
        "organic": "సేంద్రీయ ఎంపికలలో నిమ్మ పూజ్యస్ప్రే, కంపోస్ట్ మరియు పంట తిప్పడం ఉన్నాయి.",
    },
    "hi": {
        "default": "मैं फसल बीमारियों, सिंचाई, उर्वरकों, कीटनाशकों, मौसम सलाह और सरकारी योजनाओं में मदद कर सकता हूँ।",
        "disease": "रोग संबंधी सवालों के लिए, पत्ती की तस्वीर अपलोड करें और मैं संभावित समस्याओं और उपचार चरणों का सुझाव दूँगा।",
        "water": "सिंचाई से पहले मिट्टी की नमी की जाँच करें। सुबह जल्दी पानी दें और अधिक पानी न दें।",
        "fertilizer": "फसल की अवस्था और मिट्टी के परीक्षण के आधार पर संतुलित उर्वरक का उपयोग करें।",
        "pesticide": "कीटनाशकों का उपयोग केवल रोग की पुष्टि के बाद करें और सुरक्षा निर्देशों का पालन करें।",
        "weather": "भारी वर्षा या गर्मी तनाव के लिए मौसम पूर्वानुमान देखें और सिंचाई समायोजित करें।",
        "scheme": "वर्तमान योजनाओं के लिए अपने स्थानीय कृषि कार्यालय या सरकारी कृषि पोर्टल से संपर्क करें।",
        "organic": "जैविक विकल्पों में नीम स्प्रे, कंपोस्ट और फसल चक्र शामिल हैं।",
    },
}


def get_chat_reply(message: str, lang: str = "en") -> str:
    text = (message or "").lower()
    responses = CHAT_RESPONSES.get(lang, CHAT_RESPONSES["en"])
    if "disease" in text or "रोग" in text or "వ్యాధి" in text:
        return responses["disease"]
    if "water" in text or "irrig" in text or "सिंच" in text or "నీరు" in text:
        return responses["water"]
    if "fertil" in text or "उर्वर" in text or "ఎరువు" in text:
        return responses["fertilizer"]
    if "pestic" in text or "fungic" in text or "कीटनाश" in text or "కీటక" in text:
        return responses["pesticide"]
    if "weather" in text or "मौसम" in text or "వాతావరణ" in text:
        return responses["weather"]
    if "scheme" in text or "plan" in text or "योजना" in text or "పథకం" in text:
        return responses["scheme"]
    if "organic" in text or "जैविक" in text or "సేంద్రీయ" in text:
        return responses["organic"]
    return responses["default"]
