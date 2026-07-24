import streamlit as st
from PIL import Image
import random


# ==============================
# PAGE CONFIG
# ==============================

st.set_page_config(
    page_title="Plant Disease Detection",
    page_icon="🌱",
    layout="centered"
)


# ==============================
# GREEN DESIGN
# ==============================

st.markdown("""
<style>

.stApp {
    background-color: green;
}

.main-title {
    text-align: center;
    color: white;
    font-size: 30px;
    font-weight: bold;
    margin-top: 30px;
}

.subtitle {
    text-align: center;
    color: white;
    font-size: 18px;
    font-weight: bold;
    margin: 20px;
}

/* Language Dropdown */
.language-title {
    color: white;
    text-align: center;
    font-size: 17px;
    font-weight: bold;
}

/* Center Buttons */
div.stButton {
    display: flex;
    justify-content: center;
}

div.stButton > button {
    width: 260px;
    height: 52px;
    background-color: white !important;
    color: green !important;
    border-radius: 8px;
    border: none;
    font-size: 16px;
    font-weight: bold;
    margin: 10px;
}

div.stButton > button p {
    color: green !important;
    font-weight: bold;
}

div.stButton > button:hover {
    background-color: #e8f5e9 !important;
}

.info-box {
    background-color: white;
    color: black;
    padding: 20px;
    border-radius: 12px;
    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)


# ==============================
# LANGUAGE DATA
# ==============================

languages = {

    "English": {

        "title": "🌱 Plant Disease Detection System",
        "choose": "Choose an Option",
        "upload_button": "📷 Upload Plant Image",
        "symptoms_button": "📝 Enter Symptoms",
        "about_button": "📘 About Diseases",
        "upload_title": "📷 Upload Plant Image",
        "choose_image": "Choose a plant image",
        "predict": "🔍 Predict Disease",
        "back": "⬅️ Back",
        "uploaded": "Uploaded Plant Image",
        "analyzing": "Analyzing image...",
        "success": "Prediction Completed Successfully!",
        "about": "📖 About Disease",
        "prevention": "🛡️ Prevention",
        "treatment": "💊 Treatment",
        "symptoms_title": "📝 Enter Plant Symptoms",
        "symptoms_label": "Describe the plant symptoms",
        "check": "🔍 Check Disease",
        "enter_symptoms": "Please enter symptoms.",
        "received": "Symptoms received successfully.",
        "about_title": "📘 About Plant Diseases",
        "about_text": """
        🌿 Plant diseases may be caused by fungi, bacteria,
        viruses, and other pathogens.

        🔍 Early detection helps protect crops.

        📷 Upload a plant image to check for possible disease.

        🛡️ Follow proper agricultural practices for prevention.
        """,
        "language": "🌐 Select Language"

    },


    "తెలుగు": {

        "title": "🌱 మొక్కల వ్యాధుల గుర్తింపు వ్యవస్థ",
        "choose": "ఒక ఎంపికను ఎంచుకోండి",
        "upload_button": "📷 మొక్క చిత్రాన్ని అప్లోడ్ చేయండి",
        "symptoms_button": "📝 లక్షణాలను నమోదు చేయండి",
        "about_button": "📘 వ్యాధుల గురించి",
        "upload_title": "📷 మొక్క చిత్రాన్ని అప్లోడ్ చేయండి",
        "choose_image": "మొక్క చిత్రాన్ని ఎంచుకోండి",
        "predict": "🔍 వ్యాధిని గుర్తించండి",
        "back": "⬅️ వెనుకకు",
        "uploaded": "అప్లోడ్ చేసిన మొక్క చిత్రం",
        "analyzing": "చిత్రాన్ని పరిశీలిస్తోంది...",
        "success": "వ్యాధి గుర్తింపు విజయవంతంగా పూర్తయింది!",
        "about": "📖 వ్యాధి గురించి",
        "prevention": "🛡️ నివారణ",
        "treatment": "💊 చికిత్స",
        "symptoms_title": "📝 మొక్క లక్షణాలను నమోదు చేయండి",
        "symptoms_label": "మొక్క లక్షణాలను వివరించండి",
        "check": "🔍 వ్యాధిని తనిఖీ చేయండి",
        "enter_symptoms": "దయచేసి లక్షణాలను నమోదు చేయండి.",
        "received": "లక్షణాలు విజయవంతంగా స్వీకరించబడ్డాయి.",
        "about_title": "📘 మొక్కల వ్యాధుల గురించి",
        "about_text": """
        🌿 మొక్కల వ్యాధులు శిలీంధ్రాలు, బ్యాక్టీరియా,
        వైరస్‌లు మరియు ఇతర వ్యాధికారక జీవుల వల్ల రావచ్చు.

        🔍 ముందస్తు గుర్తింపు పంటలను రక్షించడంలో సహాయపడుతుంది.

        📷 సాధ్యమైన వ్యాధిని గుర్తించడానికి మొక్క చిత్రాన్ని అప్లోడ్ చేయండి.

        🛡️ సరైన వ్యవసాయ పద్ధతులను పాటించండి.
        """,
        "language": "🌐 భాషను ఎంచుకోండి"

    },


    "हिन्दी": {

        "title": "🌱 पौधों की बीमारी पहचान प्रणाली",
        "choose": "एक विकल्प चुनें",
        "upload_button": "📷 पौधे की तस्वीर अपलोड करें",
        "symptoms_button": "📝 लक्षण दर्ज करें",
        "about_button": "📘 बीमारियों के बारे में",
        "upload_title": "📷 पौधे की तस्वीर अपलोड करें",
        "choose_image": "पौधे की तस्वीर चुनें",
        "predict": "🔍 बीमारी की पहचान करें",
        "back": "⬅️ वापस",
        "uploaded": "अपलोड की गई पौधे की तस्वीर",
        "analyzing": "तस्वीर का विश्लेषण किया जा रहा है...",
        "success": "बीमारी की पहचान सफलतापूर्वक पूरी हुई!",
        "about": "📖 बीमारी के बारे में",
        "prevention": "🛡️ रोकथाम",
        "treatment": "💊 उपचार",
        "symptoms_title": "📝 पौधे के लक्षण दर्ज करें",
        "symptoms_label": "पौधे के लक्षणों का वर्णन करें",
        "check": "🔍 बीमारी की जांच करें",
        "enter_symptoms": "कृपया लक्षण दर्ज करें।",
        "received": "लक्षण सफलतापूर्वक प्राप्त हुए।",
        "about_title": "📘 पौधों की बीमारियों के बारे में",
        "about_text": """
        🌿 पौधों की बीमारियां फंगस, बैक्टीरिया,
        वायरस और अन्य रोगजनकों के कारण हो सकती हैं।

        🔍 जल्दी पहचान फसलों की रक्षा करने में मदद करती है।

        📷 संभावित बीमारी की जांच के लिए पौधे की तस्वीर अपलोड करें।

        🛡️ उचित कृषि पद्धतियों का पालन करें।
        """,
        "language": "🌐 भाषा चुनें"

    }

}


# ==============================
# DISEASE INFORMATION
# ==============================

diseases = {

    "Tomato Early Blight": {

        "about": {
            "English": "Tomato Early Blight is a fungal disease that causes dark spots and yellowing on leaves.",
            "తెలుగు": "టమాటో ఎర్లీ బ్లైట్ ఒక శిలీంధ్ర వ్యాధి. ఇది ఆకులపై నల్లటి మచ్చలు మరియు పసుపు రంగును కలిగిస్తుంది.",
            "हिन्दी": "टमाटर अर्ली ब्लाइट एक फंगल बीमारी है जो पत्तियों पर काले धब्बे और पीलापन पैदा करती है।"
        },

        "prevention": {
            "English": "Remove infected leaves, avoid overhead watering, and maintain proper plant spacing.",
            "తెలుగు": "వ్యాధి సోకిన ఆకులను తొలగించండి, ఆకులపై నేరుగా నీరు పోయవద్దు మరియు మొక్కల మధ్య సరైన దూరం ఉంచండి.",
            "हिन्दी": "संक्रमित पत्तियों को हटाएं, पत्तियों पर सीधे पानी न डालें और पौधों के बीच उचित दूरी रखें।"
        },

        "treatment": {
            "English": "Remove infected plant parts and follow recommended crop protection practices.",
            "తెలుగు": "వ్యాధి సోకిన మొక్క భాగాలను తొలగించి, సూచించిన పంట రక్షణ పద్ధతులను పాటించండి.",
            "हिन्दी": "संक्रमित पौधे के हिस्सों को हटाएं और अनुशंसित फसल सुरक्षा उपायों का पालन करें।"
        }

    },


    "Potato Late Blight": {

        "about": {
            "English": "Potato Late Blight is a serious disease that affects potato leaves and tubers.",
            "తెలుగు": "పొటాటో లేట్ బ్లైట్ ఒక తీవ్రమైన వ్యాధి. ఇది బంగాళాదుంప ఆకులు మరియు దుంపలను ప్రభావితం చేస్తుంది.",
            "हिन्दी": "आलू लेट ब्लाइट एक गंभीर बीमारी है जो आलू की पत्तियों और कंदों को प्रभावित करती है।"
        },

        "prevention": {
            "English": "Use healthy planting material, maintain proper spacing, and avoid excess moisture on leaves.",
            "తెలుగు": "ఆరోగ్యకరమైన నాటే పదార్థాన్ని ఉపయోగించండి, సరైన దూరం ఉంచండి మరియు ఆకులపై అధిక తేమను నివారించండి.",
            "हिन्दी": "स्वस्थ रोपण सामग्री का उपयोग करें, उचित दूरी रखें और पत्तियों पर अधिक नमी से बचें।"
        },

        "treatment": {
            "English": "Remove infected parts and follow suitable agricultural disease-management practices.",
            "తెలుగు": "వ్యాధి సోకిన భాగాలను తొలగించి, సరైన వ్యవసాయ వ్యాధి నిర్వహణ పద్ధతులను పాటించండి.",
            "हिन्दी": "संक्रमित हिस्सों को हटाएं और उचित कृषि रोग प्रबंधन उपायों का पालन करें।"
        }

    },


    "Apple Scab": {

        "about": {
            "English": "Apple Scab is a fungal disease that causes dark spots and lesions on apple leaves and fruits.",
            "తెలుగు": "ఆపిల్ స్కాబ్ ఒక శిలీంధ్ర వ్యాధి. ఇది ఆపిల్ ఆకులు మరియు పండ్లపై నల్లటి మచ్చలను కలిగిస్తుంది.",
            "हिन्दी": "एप्पल स्कैब एक फंगल बीमारी है जो सेब की पत्तियों और फलों पर काले धब्बे पैदा करती है।"
        },

        "prevention": {
            "English": "Remove infected leaves, maintain good air circulation, and avoid excessive moisture.",
            "తెలుగు": "వ్యాధి సోకిన ఆకులను తొలగించండి, మంచి గాలి ప్రసరణ ఉండేలా చూడండి మరియు అధిక తేమను నివారించండి.",
            "हिन्दी": "संक्रमित पत्तियों को हटाएं, अच्छी हवा का संचार बनाए रखें और अधिक नमी से बचें।"
        },

        "treatment": {
            "English": "Follow suitable disease-management practices and agricultural guidance.",
            "తెలుగు": "సరైన వ్యాధి నిర్వహణ పద్ధతులను మరియు వ్యవసాయ సూచనలను పాటించండి.",
            "हिन्दी": "उचित रोग प्रबंधन उपायों और कृषि संबंधी सलाह का पालन करें।"
        }

    },


    "Healthy Plant": {

        "about": {
            "English": "The uploaded image appears to show a healthy plant without obvious disease symptoms.",
            "తెలుగు": "అప్లోడ్ చేసిన చిత్రం ఆరోగ్యకరమైన మొక్కను చూపుతున్నట్లు కనిపిస్తోంది. స్పష్టమైన వ్యాధి లక్షణాలు కనిపించలేదు.",
            "हिन्दी": "अपलोड की गई तस्वीर एक स्वस्थ पौधे को दिखाती है। बीमारी के स्पष्ट लक्षण दिखाई नहीं दे रहे हैं।"
        },

        "prevention": {
            "English": "Continue regular monitoring, proper watering, sunlight, and good plant care.",
            "తెలుగు": "క్రమం తప్పకుండా పర్యవేక్షించండి, సరైన నీరు, సూర్యకాంతి మరియు మంచి మొక్క సంరక్షణను కొనసాగించండి.",
            "हिन्दी": "नियमित निगरानी, उचित पानी, धूप और पौधे की अच्छी देखभाल जारी रखें।"
        },

        "treatment": {
            "English": "No disease treatment is required.",
            "తెలుగు": "వ్యాధి చికిత్స అవసరం లేదు.",
            "हिन्दी": "किसी बीमारी के उपचार की आवश्यकता नहीं है।"
        }

    }

}


# ==============================
# LANGUAGE SELECTION
# ==============================

if "language" not in st.session_state:

    st.session_state.language = "English"


language = st.selectbox(
    "🌐 Select Language / భాషను ఎంచుకోండి / भाषा चुनें",
    [
        "English",
        "తెలుగు",
        "हिन्दी"
    ]
)


text = languages[language]


# ==============================
# SESSION STATE
# ==============================

if "page" not in st.session_state:

    st.session_state.page = "home"


# ==============================
# HOME PAGE
# ==============================

if st.session_state.page == "home":

    st.markdown(
        f"""
        <div class="main-title">
        {text["title"]}
        </div>
        """,
        unsafe_allow_html=True
    )


    st.markdown(
        f"""
        <div class="subtitle">
        {text["choose"]}
        </div>
        """,
        unsafe_allow_html=True
    )


    if st.button(
        text["upload_button"]
    ):

        st.session_state.page = "upload"

        st.rerun()


    if st.button(
        text["symptoms_button"]
    ):

        st.session_state.page = "symptoms"

        st.rerun()


    if st.button(
        text["about_button"]
    ):

        st.session_state.page = "about"

        st.rerun()


# ==============================
# UPLOAD IMAGE PAGE
# ==============================

elif st.session_state.page == "upload":

    st.markdown(
        f"""
        <div class="main-title">
        {text["upload_title"]}
        </div>
        """,
        unsafe_allow_html=True
    )


    uploaded_file = st.file_uploader(
        text["choose_image"],
        type=[
            "jpg",
            "jpeg",
            "png"
        ]
    )


    if uploaded_file is not None:

        image = Image.open(
            uploaded_file
        )


        st.image(
            image,
            caption=text["uploaded"],
            use_container_width=True
        )


        if st.button(
            text["predict"]
        ):

            with st.spinner(
                text["analyzing"]
            ):


                # DEMO PREDICTION
                predicted_disease = random.choice(
                    list(diseases.keys())
                )


            info = diseases[
                predicted_disease
            ]


            st.success(
                text["success"]
            )


            st.markdown(
                f"""
                <div class="info-box">

                <h2>
                ⚠️ {predicted_disease}
                </h2>

                <h3>
                {text["about"]}
                </h3>

                <p>
                {info["about"][language]}
                </p>

                <h3>
                {text["prevention"]}
                </h3>

                <p>
                {info["prevention"][language]}
                </p>

                <h3>
                {text["treatment"]}
                </h3>

                <p>
                {info["treatment"][language]}
                </p>

                </div>
                """,
                unsafe_allow_html=True
            )


    if st.button(
        text["back"]
    ):

        st.session_state.page = "home"

        st.rerun()


# ==============================
# SYMPTOMS PAGE
# ==============================

elif st.session_state.page == "symptoms":

    st.markdown(
        f"""
        <div class="main-title">
        {text["symptoms_title"]}
        </div>
        """,
        unsafe_allow_html=True
    )


    symptoms = st.text_area(
        text["symptoms_label"]
    )


    if st.button(
        text["check"]
    ):

        if symptoms:

            st.success(
                text["received"]
            )

        else:

            st.warning(
                text["enter_symptoms"]
            )


    if st.button(
        text["back"]
    ):

        st.session_state.page = "home"

        st.rerun()


# ==============================
# ABOUT DISEASES PAGE
# ==============================

elif st.session_state.page == "about":

    st.markdown(
        f"""
        <div class="main-title">
        {text["about_title"]}
        </div>
        """,
        unsafe_allow_html=True
    )


    st.markdown(
        f"""
        <div class="info-box">

        {text["about_text"]}

        </div>
        """,
        unsafe_allow_html=True
    )


    if st.button(
        text["back"]
    ):

        st.session_state.page = "home"

        st.rerun()