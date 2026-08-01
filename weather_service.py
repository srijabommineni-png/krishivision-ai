# -*- coding: utf-8 -*-

def get_weather_intelligence(city="Bidralli", lat=None, lon=None, lang="en"):
    city_telemetry = {
        "Bidralli": {
            "en": {"temp": "28°C", "cond": "Partly Cloudy with Moderate Humidity", "hum": "65%", "rain": "0.4 mm", 
                   "status": "Favorable light showers; optimal condition for standing crops.",
                   "advisory": "Maintain normal field operations. Watch out for localized morning fog.",
                   "risk": "Low Risk. Minimal nutrient leaching expected in root zone.",
                   "advice": "Soil moisture is stable. Moderate watering required.",
                   "volume": "Recommended Irrigation Volume: 25 mm (Approx. 250,000 liters per hectare)."},
            "hi": {"temp": "28°C", "cond": "आंशिक रूप से बादल और मध्यम आर्द्रता", "hum": "65%", "rain": "0.4 मिमी", 
                   "status": "अनुकूल हल्की बौछारें; खड़ी फसलों के लिए आदर्श स्थिति।",
                   "advisory": "सामान्य खेत संचालन बनाए रखें। सुबह के स्थानीय कोहरे से सावधान रहें।",
                   "risk": "कम जोखिम। जड़ क्षेत्र में न्यूनतम पोषक तत्वों के बहने की संभावना।",
                   "advice": "मिट्टी की नमी स्थिर है। मध्यम सिंचाई की आवश्यकता है।",
                   "volume": "अनुशंसित सिंचाई मात्रा: 25 मिमी (लगभग 2,50,000 लीटर प्रति हेक्टेयर)।"},
            "te": {"temp": "28°C", "cond": "పాక్షికంగా మేఘావృతమై ఉంది, మోస్తరు తేమ", "hum": "65%", "rain": "0.4 మి.మీ", 
                   "status": "అనుకూలమైన తేలికపాటి వర్షాలు; పంటలకు చాలా అనుకూలమైన వాతావరణం.",
                   "advisory": "సాధారణ వ్యవసాయ పనులను కొనసాగించండి. ఉదయం పొగమంచు పట్ల అప్రమత్తంగా ఉండండి.",
                   "risk": "తక్కువ ప్రమాదం. పోషకాలు కొట్టుకుపోయే అవకాశం చాలా తక్కువ.",
                   "advice": "నేల తేమ స్థిరంగా ఉంది. మోస్తరు నీటిపారుదల అవసరం.",
                   "volume": "సిఫార్సు చేయబడిన నీటిపారుదల పరిమాణం: 25 మి.మీ (హెక్టార్‌కు సుమారు 2,50,000 లీటర్లు)."}
        },
        "Hyderabad": {
            "en": {"temp": "32°C", "cond": "Sunny & Warm with Clear Skies", "hum": "45%", "rain": "0.0 mm", 
                   "status": "Dry spell continuing; ensure adequate water supply for young crops.",
                   "advisory": "High evaporation rate expected. Schedule irrigation during early morning hours.",
                   "risk": "Moderate Risk. Monitor nitrogen uptake efficiency closely.",
                   "advice": "Soil drying out. Increased irrigation frequency recommended.",
                   "volume": "Recommended Irrigation Volume: 35 mm (Approx. 350,000 liters per hectare)."},
            "hi": {"temp": "32°C", "cond": "धूप और साफ आसमान के साथ गर्म", "hum": "45%", "rain": "0.0 मिमी", 
                   "status": "शुष्क दौर जारी; युवा फसलों के लिए पर्याप्त पानी सुनिश्चित करें।",
                   "advisory": "उच्च वाष्पीकरण की उम्मीद है। सुबह तड़के सिंचाई करें।",
                   "risk": "मध्यम जोखिम। नाइट्रोजन अवशोषण दक्षता की बारीकी से निगरानी करें।",
                   "advice": "मिट्टी सूख रही है। सिंचाई की आवृत्ति बढ़ाने की सलाह दी जाती है।",
                   "volume": "अनुशंसित सिंचाई मात्रा: 35 मिमी (लगभग 3,50,000 लीटर प्रति हेक्टेयर)।"},
            "te": {"temp": "32°C", "cond": "ఎండగా మరియు వెచ్చగా ఉంటుంది", "hum": "45%", "rain": "0.0 మి.మీ", 
                   "status": "పొడి వాతావరణం కొనసాగుతోంది; యువ పంటలకు తగినంత నీటి సరఫరా ఉండాలి.",
                   "advisory": "ఎండ తీవ్రత ఎక్కువగా ఉంటుంది. ఉదయాన్నే నీటిపారుదల చేయండి.",
                   "risk": "మధ్యస్థ ప్రమాదం. నత్రజని శోషణను గమనించండి.",
                   "advice": "నేల ఎండిపోతోంది. నీటిపారుదల మోతాదు పెంచాలి.",
                   "volume": "సిఫార్సు చేయబడిన నీటిపారుదల పరిమాణం: 35 మి.మీ (హెక్టార్‌కు సుమారు 3,50,000 లీటర్లు)."}
        },
        "Bengaluru": {
            "en": {"temp": "24°C", "cond": "Cool & Breezy with Light Drizzle", "hum": "78%", "rain": "2.5 mm", 
                   "status": "Favorable moisture levels; great conditions for leafy greens and vegetables.",
                   "advisory": "Postpone chemical spraying due to expected light afternoon drizzle.",
                   "risk": "Low Risk. Good nutrient retention in fertile topsoil.",
                   "advice": "Moisture levels are optimal. Light supplementary watering only.",
                   "volume": "Recommended Irrigation Volume: 15 mm (Approx. 150,000 liters per hectare)."},
            "hi": {"temp": "24°C", "cond": "हल्की बूंदाबांदी के साथ ठंडी हवा", "hum": "78%", "rain": "2.5 मिमी", 
                   "status": "अनुकूल नमी स्तर; पत्तेदार सब्जियों के लिए बढ़िया स्थिति।",
                   "advisory": "दोपहर की हल्की बौछारों के कारण कीटनाशक छिड़काव स्थगित करें।",
                   "risk": "कम जोखिम। उपजाऊ ऊपरी मिट्टी में पोषक तत्व अच्छे से बने हैं।",
                   "advice": "नमी का स्तर इष्टतम है। केवल हल्की अतिरिक्त पानी की आवश्यकता।",
                   "volume": "अनुशंसित सिंचाई मात्रा: 15 मिमी (लगभग 1,50,000 लीटर प्रति हेक्टेयर)।"},
            "te": {"temp": "24°C", "cond": "చల్లని గాలులతో కూడిన తేలికపాటి జల్లులు", "hum": "78%", "rain": "2.5 మి.మీ", 
                   "status": "అనుకూలమైన తేమ స్థాయిలు; ఆకుకూరలు మరియు కూరగాయలకు మంచి వాతావరణం.",
                   "advisory": "మధ్యాహ్నం వర్షం పడే అవకాశం ఉన్నందున రసాయన పిచికారీలను వాయిదా వేయండి.",
                   "risk": "తక్కువ ప్రమాదం. పోషకాలు నేలలోనే ఉంటాయి.",
                   "advice": "తేమ సరైన స్థాయిలో ఉంది. తేలికపాటి నీరు చాలిపోతుంది.",
                   "volume": "సిఫార్సు చేయబడిన నీటిపారుదల పరిమాణం: 15 మి.మీ (హెక్టార్‌కు సుమారు 1,50,000 లీటర్లు)."}
        },
        "Pune": {
            "en": {"temp": "29°C", "cond": "Pleasant with Scattered Showers", "hum": "68%", "rain": "1.2 mm", 
                   "status": "Balanced climatic conditions supporting horticulture and orchards.",
                   "advisory": "Monitor orchard drainage systems to prevent water stagnation.",
                   "risk": "Low-Moderate Risk. Check for early fungal spore development.",
                   "advice": "Moderate field moisture. Standard irrigation schedule applies.",
                   "volume": "Recommended Irrigation Volume: 20 mm (Approx. 200,000 liters per hectare)."},
            "hi": {"temp": "29°C", "cond": "छिटपुट बौछारों के साथ सुहावना मौसम", "hum": "68%", "rain": "1.2 मिमी", 
                   "status": "बागवानी और फलों के बागों के लिए संतुलित जलवायु स्थिति।",
                   "advisory": "पानी के ठहराव को रोकने के लिए बाग की जल निकासी प्रणाली की निगरानी करें।",
                   "risk": "कम-मध्यम जोखिम। शुरुआती कवक बीजाणु विकास की जाँच करें।",
                   "advice": "मध्यम खेत की नमी। मानक सिंचाई अनुसूची लागू होती है।",
                   "volume": "अनुशंसित सिंचाई मात्रा: 20 मिमी (लगभग 2,00,000 लीटर प्रति हेक्टेयर)।"},
            "te": {"temp": "29°C", "cond": "అక్కడక్కడ వర్షాలతో ఆహ్లాదకరమైన వాతావరణం", "hum": "68%", "rain": "1.2 మి.మీ", 
                   "status": "తోటలు మరియు పండ్ల చెట్లకు అనుకూలమైన వాతావరణం.",
                   "advisory": "నీరు నిల్వ ఉండకుండా తోటల డ్రైనేజీ వ్యవస్థను పరిశీలించండి.",
                   "risk": "తక్కువ-మధ్యస్థ ప్రమాదం. శిలీంద్రాల వ్యాప్తిని గమనించండి.",
                   "advice": "మోస్తరు నేల తేమ. సాధారణ నీటిపారుదల షెడ్యూల్ వర్తిస్తుంది.",
                   "volume": "సిఫార్సు చేయబడిన నీటిపారుదల పరిమాణం: 20 మి.మీ (హెక్టార్‌కు సుమారు 2,00,000 లీటర్లు)."}
        },
        "Vijayawada": {
            "en": {"temp": "34°C", "cond": "Humid & Warm with Coastal Breezes", "hum": "80%", "rain": "0.8 mm", 
                   "status": "High humidity conditions; ideal for paddy cultivation cycles.",
                   "advisory": "Ensure proper field drainage to manage high humidity stress.",
                   "risk": "Moderate Risk. Higher susceptibility to stem borer or fungal rust.",
                   "advice": "Paddy fields require controlled standing water levels.",
                   "volume": "Recommended Irrigation Volume: 40 mm (Approx. 400,000 liters per hectare)."},
            "hi": {"temp": "34°C", "cond": "तटीय हवाओं के साथ उमस भरा और गर्म", "hum": "80%", "rain": "0.8 मिमी", 
                   "status": "उच्च आर्द्रता की स्थिति; धान की खेती के चक्र के लिए आदर्श।",
                   "advisory": "उच्च आर्द्रता के तनाव को प्रबंधित करने के लिए उचित खेत जल निकासी सुनिश्चित करें।",
                   "risk": "मध्यम जोखिम। तना छेदक या कवक के प्रति अधिक संवेदनशीलता।",
                   "advice": "धान के खेतों में नियंत्रित खड़े पानी के स्तर की आवश्यकता होती है।",
                   "volume": "अनुशंसित सिंचाई मात्रा: 40 मिमी (लगभग 4,00,000 लीटर प्रति हेक्टेयर)।"},
            "te": {"temp": "34°C", "cond": "తేమతో కూడిన వెచ్చని వాతావరణం", "hum": "80%", "rain": "0.8 మి.మీ", 
                   "status": "అధిక తేమ పరిస్థితులు; వరి సాగుకు అనుకూలమైన సమయం.",
                   "advisory": "అధిక తేమ ఒత్తిడిని నిర్వహించడానికి పొలంలో సరైన నీటి పారుదల ఉండాలి.",
                   "risk": "మధ్యస్థ ప్రమాదం. కాండం తొలుచు పురుగు లేదా తెగుళ్ల పట్ల జాగ్రత్త.",
                   "advice": "వరి పొలాలకు నియంత్రిత నీటి మట్టాలు అవసరం.",
                   "volume": "సిఫార్సు చేయబడిన నీటిపారుదల పరిమాణం: 40 మి.మీ (హెక్టార్‌కు సుమారు 4,00,000 లీటర్లు)."}
        }
    }
    
    selected_city = city if city in city_telemetry else "Bidralli"
    selected_lang = lang if lang in ["en", "hi", "te"] else "en"
    data = city_telemetry[selected_city][selected_lang]
    
    display_cities = {
        "en": selected_city,
        "hi": {"Bidralli": "बिड्रल्ली", "Hyderabad": "हैदराबाद", "Bengaluru": "बेंगलुरु", "Pune": "पुणे", "Vijayawada": "विजयवाड़ा"}.get(selected_city, selected_city),
        "te": {"Bidralli": "బిడ్రల్లి", "Hyderabad": "హైదరాబాద్", "Bengaluru": "బెంగళూరు", "Pune": "పుణె", "Vijayawada": "విజయవాడ"}.get(selected_city, selected_city)
    }

    return {
        "city": display_cities[selected_lang],
        "temperature": data["temp"],
        "condition": data["cond"],
        "humidity": data["hum"],
        "rainfall": data["rain"],
        "rain_status": data["status"],
        "advisory": data["advisory"],
        "soil_risk": data["risk"],
        "irrigation_advice": data["advice"],
        "volume_recommendation": data["volume"]
    }