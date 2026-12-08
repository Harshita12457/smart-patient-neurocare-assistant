import streamlit as st
import pandas as pd
from pathlib import Path
from src.predictor import predict_disease, get_available_symptoms

# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="NeuroCare | Smart Patient",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

ROOT = Path(__file__).resolve().parent
MEDICINE_FILE = ROOT / "data" / "medicine_information.csv"

# ============================================================
# DESIGN SYSTEM
# ============================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --ink: #142B45;
    --muted: #718096;
    --teal: #087E8B;
    --teal-dark: #066674;
    --teal-soft: #E8F5F5;
    --line: #E5ECF2;
    --canvas: #F5F8FB;
    --white: #FFFFFF;
}
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
.stApp { background: var(--canvas); color: var(--ink); }
.block-container {
    max-width: 1440px;
    padding: 1.6rem 2.2rem 3rem 2.2rem;
}
[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid var(--line);
}
[data-testid="stSidebar"] > div:first-child { padding-top: 1.3rem; }
.brand-lockup {
    display:flex; align-items:center; gap:12px;
    padding: 8px 8px 22px 8px; border-bottom:1px solid var(--line);
    margin-bottom:20px;
}
.brand-mark {
    width:44px; height:44px; border-radius:14px;
    display:flex; align-items:center; justify-content:center;
    background:linear-gradient(145deg,#0A8190,#075B70);
    color:#fff; font-size:23px; box-shadow:0 7px 16px #087e8b30;
}
.brand-name { color:var(--ink); font-family:Manrope,sans-serif; font-size:17px; font-weight:800; line-height:1.15; }
.brand-sub { color:var(--muted); font-size:11px; letter-spacing:.08em; text-transform:uppercase; margin-top:4px; }
.side-caption { color:#94A3B8; font-size:10px; font-weight:700; letter-spacing:.12em; text-transform:uppercase; padding:8px 8px 4px; }
.hero {
    background:linear-gradient(115deg,#103B59 0%,#0B6677 58%,#0D8990 100%);
    border-radius:22px; padding:30px 34px; color:white; position:relative;
    overflow:hidden; box-shadow:0 14px 32px rgba(16,59,89,.13);
}
.hero:after {
    content:""; position:absolute; width:260px; height:260px; border-radius:50%;
    right:-65px; top:-115px; border:1px solid rgba(255,255,255,.16);
    box-shadow:0 0 0 28px rgba(255,255,255,.035),0 0 0 58px rgba(255,255,255,.025);
}
.hero-kicker { color:#B9E8E8; font-size:11px; font-weight:700; letter-spacing:.15em; text-transform:uppercase; }
.hero h1 { color:#fff !important; font-family:Manrope,sans-serif; font-size:31px; font-weight:800; margin:8px 0 7px; }
.hero p { color:#E0F1F3 !important; max-width:720px; font-size:14px; margin:0; line-height:1.65; }
.page-heading { font-family:Manrope,sans-serif; color:var(--ink); font-size:25px; font-weight:800; margin:4px 0 3px; }
.page-sub { color:var(--muted); font-size:13px; margin-bottom:22px; }
.eyebrow { color:var(--teal); font-size:10px; font-weight:800; letter-spacing:.14em; text-transform:uppercase; }
.metric-card {
    background:#fff; border:1px solid var(--line); border-radius:16px;
    padding:17px 18px; min-height:104px; box-shadow:0 3px 12px rgba(24,55,83,.035);
}
.metric-label { color:var(--muted); font-size:12px; font-weight:600; }
.metric-value { color:var(--ink); font-family:Manrope,sans-serif; font-size:25px; font-weight:800; margin-top:5px; }
.metric-note { color:#91A0AF; font-size:11px; margin-top:2px; }
.panel {
    background:#fff; border:1px solid var(--line); border-radius:18px;
    padding:20px 22px; box-shadow:0 3px 14px rgba(24,55,83,.035);
}
.panel-title { font-family:Manrope,sans-serif; color:var(--ink); font-size:16px; font-weight:800; margin-bottom:4px; }
.panel-desc { color:var(--muted); font-size:12px; margin-bottom:14px; }
.pill {
    display:inline-block; padding:5px 10px; border-radius:999px;
    background:#E8F5F5; color:#08717D; font-size:11px; font-weight:700;
}
.result-banner {
    border:1px solid #CDE8E7; background:linear-gradient(110deg,#F0FAF9,#FFFFFF);
    border-radius:18px; padding:22px 24px;
}
.result-label { color:#087E8B; text-transform:uppercase; letter-spacing:.12em; font-size:10px; font-weight:800; }
.result-name { color:#14334A; font-family:Manrope,sans-serif; font-size:27px; font-weight:800; margin-top:5px; }
.small-muted { color:var(--muted); font-size:12px; }
div[data-testid="stForm"] {
    background:#fff; border:1px solid var(--line); border-radius:18px;
    padding:22px; box-shadow:0 3px 14px rgba(24,55,83,.035);
}
.stTextInput input, .stTextArea textarea, .stNumberInput input,
.stSelectbox [data-baseweb="select"], .stMultiSelect [data-baseweb="select"] {
    border-radius:10px !important;
}
.stButton button, .stFormSubmitButton button {
    border-radius:10px; min-height:42px; font-weight:700;
    border:1px solid #087E8B; transition:all .15s ease;
}
.stButton button[kind="primary"], .stFormSubmitButton button[kind="primary"] {
    background:#087E8B; color:#fff;
}
.stButton button[kind="primary"]:hover, .stFormSubmitButton button[kind="primary"]:hover {
    background:#066674; border-color:#066674; color:#fff;
}
div[data-testid="stExpander"] {
    background:#fff; border:1px solid var(--line); border-radius:12px; overflow:hidden;
}
div[data-testid="stAlert"] { border-radius:12px; }
hr { border-color:var(--line); }
footer { visibility:hidden; }
@media(max-width:800px) {
    .block-container { padding:1rem 1rem 2rem; }
    .hero { padding:23px 21px; }
    .hero h1 { font-size:25px; }
    .result-name { font-size:22px; }
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# DATA: 38 DISEASE DESCRIPTIONS
# ============================================================
DISEASE_DESCRIPTIONS = {
    "alzheimer disease": "Alzheimer's disease is a progressive brain disorder that gradually affects memory, thinking, learning and daily activities. It is the most common cause of dementia.",
    "bell palsy": "Bell's palsy is a condition involving sudden weakness or paralysis of the muscles on one side of the face. It is commonly associated with dysfunction of the facial nerve.",
    "brachial neuritis": "Brachial neuritis affects the brachial plexus, a network of nerves connecting the neck and shoulder to the arm. It can cause shoulder or arm pain, weakness and sometimes muscle wasting.",
    "brain cancer": "Brain cancer involves abnormal growth of cells in the brain or nearby structures. Symptoms depend on the tumour's location, size and growth rate and may include headaches, seizures, vision problems or behaviour changes.",
    "carpal tunnel syndrome": "Carpal tunnel syndrome occurs when the median nerve is compressed at the wrist. It can cause numbness, tingling, pain and weakness in the hand, particularly the thumb and first few fingers.",
    "cerebral edema": "Cerebral edema means swelling caused by excess fluid accumulating in brain tissue. It can increase pressure inside the skull and may occur after injury, infection, stroke or other brain conditions.",
    "cerebral palsy": "Cerebral palsy is a group of permanent disorders affecting movement, muscle tone, posture and coordination. It results from damage or abnormal development of the developing brain.",
    "concussion": "A concussion is a mild traumatic brain injury usually caused by a blow or impact to the head or body. It can temporarily affect memory, balance, concentration and normal brain functioning.",
    "cranial nerve palsy": "Cranial nerve palsy occurs when one or more cranial nerves do not function properly. Depending on the nerve affected, it may cause problems with eye movement, facial movement, swallowing, hearing or sensation.",
    "dementia": "Dementia is a general term for a decline in memory, thinking and other cognitive abilities that interferes with everyday life. It can result from different conditions, including Alzheimer's disease and vascular disease.",
    "diabetic peripheral neuropathy": "Diabetic peripheral neuropathy is nerve damage associated with diabetes. It commonly affects the feet and legs and may cause burning, tingling, numbness or pain.",
    "epilepsy": "Epilepsy is a neurological disorder characterised by a tendency to have recurrent unprovoked seizures. Seizures occur because of abnormal electrical activity in the brain and can affect awareness, movement or sensation.",
    "essential tremor": "Essential tremor is a neurological movement disorder that causes involuntary rhythmic shaking. It often affects the hands and may become noticeable while writing, eating or holding objects.",
    "headache after lumbar puncture": "A headache after lumbar puncture can occur following a procedure in which fluid is collected from the lower back. It is often related to leakage of cerebrospinal fluid and may worsen when sitting or standing.",
    "hemiplegia": "Hemiplegia refers to paralysis affecting one side of the body. It can occur when the brain or nervous system pathways controlling movement are damaged, for example after a stroke.",
    "hydrocephalus": "Hydrocephalus is a condition in which excess cerebrospinal fluid accumulates within the brain's ventricles. This can enlarge the ventricles and increase pressure on surrounding brain tissue.",
    "intracerebral hemorrhage": "Intracerebral hemorrhage is bleeding directly inside brain tissue after a blood vessel ruptures. It can lead to sudden headache, weakness, vomiting or altered consciousness.",
    "intracranial hemorrhage": "Intracranial hemorrhage refers broadly to bleeding inside the skull. It may occur within brain tissue or in spaces surrounding the brain and is a potentially life-threatening emergency.",
    "meniere disease": "Meniere's disease is an inner-ear disorder that can cause repeated episodes of vertigo, fluctuating hearing loss, tinnitus and a feeling of fullness or pressure in the affected ear.",
    "meningitis": "Meningitis is inflammation of the protective membranes surrounding the brain and spinal cord. It can be caused by viruses, bacteria or fungi and may cause fever, headache and neck stiffness.",
    "migraine": "Migraine is a neurological condition characterised by recurring headache attacks, often with throbbing pain. It may also involve nausea, sensitivity to light or sound and, in some people, visual or sensory aura.",
    "mononeuritis": "Mononeuritis refers to inflammation or damage involving a single peripheral nerve. It may cause pain, numbness, tingling or weakness in the area supplied by that nerve.",
    "multiple sclerosis": "Multiple sclerosis is an autoimmune neurological disease in which the immune system damages the protective myelin covering of nerves in the brain and spinal cord. Symptoms may include vision problems, weakness, numbness and balance difficulties.",
    "myasthenia gravis": "Myasthenia gravis is an autoimmune disorder affecting communication between nerves and muscles. It causes muscle weakness that typically becomes worse with activity and improves with rest.",
    "narcolepsy": "Narcolepsy is a chronic neurological sleep disorder that affects the brain's ability to regulate sleep and wakefulness. It can cause excessive daytime sleepiness and, in some people, cataplexy.",
    "nerve impingement near the shoulder": "Nerve impingement near the shoulder occurs when a nerve supplying the shoulder or arm becomes compressed or irritated. It may cause pain, tingling, numbness or weakness extending into the arm or hand.",
    "neuralgia": "Neuralgia is nerve pain that occurs due to irritation, injury or dysfunction of a nerve. It may feel sharp, burning, stabbing or electric-shock-like and can affect different parts of the body.",
    "parkinson disease": "Parkinson's disease is a progressive neurological disorder affecting movement. It is associated with the loss of dopamine-producing brain cells and may cause tremors, muscle stiffness, slowed movement and balance difficulties.",
    "peripheral nerve disorder": "A peripheral nerve disorder affects nerves outside the brain and spinal cord. Symptoms may include numbness, tingling, burning pain, muscle weakness or reduced sensation.",
    "sciatica": "Sciatica refers to pain caused by irritation or compression of the sciatic nerve or its roots. Pain commonly travels from the lower back through the buttock and down one leg.",
    "spina bifida": "Spina bifida is a birth defect in which the spine and spinal cord do not develop completely during early pregnancy. Effects vary and may include leg weakness, reduced sensation and bladder or bowel difficulties.",
    "spinal stenosis": "Spinal stenosis is the narrowing of spaces within the spinal canal or nerve openings, which can put pressure on the spinal cord or nerves. It may cause back or neck pain, numbness, weakness or difficulty walking.",
    "stroke": "A stroke occurs when blood flow to part of the brain is interrupted or when a blood vessel in the brain ruptures. It can cause sudden weakness, facial drooping, speech difficulties, vision changes or loss of balance.",
    "subarachnoid hemorrhage": "Subarachnoid hemorrhage is bleeding into the space between the brain and the membrane covering it. It can cause a sudden, extremely severe headache and requires immediate emergency medical attention.",
    "subdural hemorrhage": "Subdural hemorrhage is bleeding between membranes surrounding the brain. It often occurs when veins are damaged, sometimes after a head injury, and can place pressure on the brain.",
    "tension headache": "A tension-type headache usually causes mild to moderate pressing or tightening pain around the head. It may also involve tenderness in the scalp, neck or shoulder muscles.",
    "torticollis": "Torticollis is a condition in which the neck muscles cause the head to tilt or turn to one side. It may be present from birth or develop later due to muscle problems, injury or other causes.",
    "trigeminal neuralgia": "Trigeminal neuralgia is a chronic pain condition affecting the trigeminal nerve. It causes sudden, severe, electric-shock-like facial pain, often triggered by touching the face, chewing or brushing the teeth.",
}

# ============================================================
# EMERGENCY CHECK
# ============================================================
EMERGENCY_TERMS = [
    "chest pain", "difficulty breathing", "shortness of breath",
    "loss of consciousness", "unconscious", "severe bleeding",
    "sudden weakness", "one sided weakness", "sudden numbness",
    "facial drooping", "slurred speech", "sudden vision loss",
    "sudden severe headache", "seizure", "seizures",
    "severe head injury",
]

def check_emergency_symptoms(selected):
    found = []
    for symptom in selected:
        normalized = str(symptom).replace("_", " ").lower().strip()
        if any(term in normalized for term in EMERGENCY_TERMS):
            found.append(symptom)
    return found

# ============================================================
# DATA LOADERS
# ============================================================
@st.cache_data
def load_symptoms():
    items = get_available_symptoms()
    if isinstance(items, pd.DataFrame):
        if "symptom" in items.columns:
            items = items["symptom"].tolist()
        else:
            items = items.iloc[:, 0].tolist()
    elif isinstance(items, dict):
        items = list(items.keys())

    # Extra app-level safeguard: never show this feature in the symptom picker,
    # even if an older cached symptom list or predictor version returns it.
    excluded_symptoms = {
        "eye_moves_abnormally",
        "abnormal movement of eye",
        "abnormal_movement_of_eye",
    }

    cleaned_items = []
    for item in items:
        symptom = str(item).strip()
        normalized = symptom.replace("_", " ").strip().lower()
        if symptom and symptom.lower() not in excluded_symptoms and normalized not in {
            "eye moves abnormally",
            "abnormal movement of eye",
        }:
            cleaned_items.append(symptom)

    return sorted(set(cleaned_items), key=str.lower)

@st.cache_data
def load_medicines():
    if not MEDICINE_FILE.exists():
        return pd.DataFrame()
    data = pd.read_csv(MEDICINE_FILE).fillna("")
    if "disease" not in data.columns:
        return pd.DataFrame()
    data["disease_normalized"] = (
        data["disease"].astype(str).str.replace("_", " ", regex=False).str.strip().str.lower()
    )
    return data

def nice_name(value):
    return str(value).replace("_", " ").strip().title()

def get_prediction_name(result):
    if isinstance(result, dict):
        for key in ("disease", "predicted_disease", "prediction", "label"):
            if result.get(key) is not None:
                return str(result[key])
    if isinstance(result, (tuple, list)) and result:
        return str(result[0])
    return str(result)

def get_prediction_score(result):
    if isinstance(result, dict):
        for key in ("probability", "score", "confidence"):
            if result.get(key) is not None:
                try:
                    return float(result[key])
                except (TypeError, ValueError):
                    return None
    return None

def metric_card(label, value, note=""):
    st.markdown(
        f"""<div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-note">{note}</div>
        </div>""",
        unsafe_allow_html=True,
    )

def show_medicine_info(disease):
    medicines = load_medicines()
    if medicines.empty:
        st.info("The medicine information file is not available yet.")
        return
    matches = medicines[medicines["disease_normalized"] == disease.lower()]
    if matches.empty:
        st.info("No medicine information has been entered for this condition yet. This does not mean that no treatment exists.")
        return

    status_col = "record_status" if "record_status" in matches.columns else None
    verified = matches[matches[status_col].astype(str).str.lower().eq("verified")] if status_col else matches.iloc[0:0]
    preliminary = matches[matches.index.isin(verified.index) == False] if status_col else matches

    if not verified.empty:
        st.markdown("#### Verified information")
        for _, row in verified.iterrows():
            title = str(row.get("brand_name", "")).strip() or str(row.get("medicine_name", "")).strip() or "Medicine information"
            with st.expander(title):
                show_medicine_record(row)

    if not preliminary.empty:
        st.markdown("#### Preliminary entries — require verification")
        st.caption("These entries are educational references supplied for the project. Confirm the exact product, active ingredient, indication and source before treating them as verified.")
        for _, row in preliminary.iterrows():
            title = str(row.get("brand_name", "")).strip() or str(row.get("medicine_name", "")).strip() or "Medicine information"
            with st.expander(title):
                show_medicine_record(row)

def show_medicine_record(row):
    fields = [
        ("Active ingredient", "active_ingredient"),
        ("Composition / strength", "composition_with_strength"),
        ("Dosage form", "dosage_form"),
        ("Manufacturer / marketer", "manufacturer_marketer"),
        ("Indication / notes", "common_uses"),
        ("Common side effects", "common_side_effects"),
        ("Cautions", "cautions"),
    ]
    for label, key in fields:
        value = str(row.get(key, "")).strip()
        if value:
            st.markdown(f"**{label}:** {value}")

# ============================================================
# SESSION STATE
# ============================================================
def navigate_to(page_name):
    st.session_state.page = page_name
defaults = {
    "page": "Overview",
    "patient_profile": None,
    "selected_symptoms": [],
    "prediction_result": None,
    "last_assessed_symptoms": [],
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ============================================================
# SIDEBAR NAVIGATION
# ============================================================
with st.sidebar:
    st.markdown("""
    <div class="brand-lockup">
        <div class="brand-mark">🧠</div>
        <div>
            <div class="brand-name">NeuroCare</div>
            <div class="brand-sub">Smart Patient Assistant</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="side-caption">Workspace</div>', unsafe_allow_html=True)
    page = st.radio(
        "Navigation",
        ["Overview", "Patient Profile", "Symptom Assessment", "Disease Library"],
        key="page",
        label_visibility="collapsed",
    )
    st.markdown("---")
    if st.session_state.patient_profile:
        patient_name = st.session_state.patient_profile.get("name", "Patient")
        st.markdown("**Signed in as**")
        st.markdown(f"🟢 {patient_name}")
    else:
        st.markdown("**Patient status**")
        st.caption("Profile not registered")
    st.markdown("---")
    st.caption("RESEARCH PROTOTYPE")
    st.caption("For educational information only. Not a diagnostic or prescribing tool.")

# ============================================================
# SHARED HERO
# ============================================================
if page == "Overview":
    st.markdown("""
    <div class="hero">
        <div class="hero-kicker">Neurological health information platform</div>
        <h1>Understand your symptoms.<br>Make informed next steps.</h1>
        <p>Smart Patient brings together a symptom assessment research model, patient health profile and an educational library of neurological conditions.</p>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown(f"""
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:20px;">
      <div>
        <div class="eyebrow">SMART PATIENT / NEUROCARE</div>
        <div class="page-heading">{page}</div>
        <div class="page-sub">Your neurological health information workspace</div>
      </div>
      <div class="pill">● Research prototype</div>
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# OVERVIEW PAGE
# ============================================================
if page == "Overview":
    profile_status = "Complete" if st.session_state.patient_profile else "Pending"
    st.markdown(
        f'<div class="panel"><div class="metric-label">PATIENT PROFILE</div>'
        f'<div class="metric-value">{profile_status}</div>'
        f'<div class="metric-note">Registration status</div></div>',
        unsafe_allow_html=True
    )

    st.write("")
    left, right = st.columns([1.35, 1], gap="large")
    with left:
        st.markdown('<div class="panel"><div class="panel-title">Start with an assessment</div><div class="panel-desc">Select symptoms and view an AI-generated research prediction with relevant educational information.</div></div>', unsafe_allow_html=True)
        
        st.button("Start symptom assessment  →", type="primary", use_container_width=True, on_click=navigate_to, args=("Symptom Assessment",))
            
        st.markdown('<div class="panel"><div class="panel-title">Explore the disease library</div><div class="panel-desc">Browse concise descriptions of all neurological conditions included in this project.</div></div>', unsafe_allow_html=True)
        
        st.button("Explore disease library  →", use_container_width=True, on_click=navigate_to, args=("Disease Library",))
            
    with right:
        st.markdown("""
        <div class="panel">
          <div class="panel-title">How NeuroCare works</div>
          <div class="panel-desc">A simple, guided workflow</div>
          <div style="display:flex;gap:13px;margin:16px 0;">
            <div class="brand-mark" style="width:34px;height:34px;font-size:15px;">01</div>
            <div><b style="color:#142B45">Create your profile</b><div class="small-muted">Enter basic details and relevant health history.</div></div>
          </div>
          <div style="display:flex;gap:13px;margin:16px 0;">
            <div class="brand-mark" style="width:34px;height:34px;font-size:15px;">02</div>
            <div><b style="color:#142B45">Select symptoms</b><div class="small-muted">Search and select the symptoms you are experiencing.</div></div>
          </div>
          <div style="display:flex;gap:13px;margin:16px 0;">
            <div class="brand-mark" style="width:34px;height:34px;font-size:15px;">03</div>
            <div><b style="color:#142B45">Review information</b><div class="small-muted">See the model output and educational context.</div></div>
          </div>
        </div>
        """, unsafe_allow_html=True)
        st.write("")
        st.warning("If you have sudden facial drooping, one-sided weakness, speech difficulty, a seizure, severe sudden headache or trouble breathing, seek emergency care. Do not wait for an AI result.")

# ============================================================
# PATIENT PROFILE PAGE
# ============================================================
elif page == "Patient Profile":
    st.markdown('<div class="page-sub">Your information stays in this active app session and is used for context only. It is not sent to the prediction model.</div>', unsafe_allow_html=True)
    existing = st.session_state.patient_profile or {}
    with st.form("profile_form", border=False):
        st.markdown("#### Personal details")
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Full name *", value=existing.get("name", ""))
            age = st.number_input("Age *", min_value=1, max_value=120, value=int(existing.get("age", 18)))
        with col2:
            gender = st.selectbox("Gender", ["Prefer not to say", "Female", "Male", "Other"],
                                  index=["Prefer not to say", "Female", "Male", "Other"].index(existing.get("gender", "Prefer not to say")))
        st.markdown("#### Health background")
        medical_conditions = st.text_area("Existing medical conditions", value=existing.get("medical_conditions", ""), placeholder="e.g. diabetes, hypertension...")
        previous_illnesses = st.text_area("Previous illnesses or surgeries", value=existing.get("previous_illnesses", ""))
        col3, col4 = st.columns(2)
        with col3:
            allergies = st.text_area("Known allergies", value=existing.get("allergies", ""), placeholder="List medicine or other allergies...")
        with col4:
            current_medicines = st.text_area("Current medicines", value=existing.get("current_medicines", ""), placeholder="List current medicines...")
        submitted = st.form_submit_button("Save patient profile", type="primary", use_container_width=True)
        if submitted:
            if not name.strip():
                st.error("Please enter the patient's name.")
            else:
                st.session_state.patient_profile = {
                    "name": name.strip(), "age": int(age), "gender": gender,
                    "medical_conditions": medical_conditions.strip(),
                    "previous_illnesses": previous_illnesses.strip(),
                    "allergies": allergies.strip(),
                    "current_medicines": current_medicines.strip(),
                }
                st.success("Patient profile saved.")
                st.rerun()

    if st.session_state.patient_profile:
        st.markdown("#### Saved profile summary")
        p = st.session_state.patient_profile
        a, b, c = st.columns(3)
        with a:
            metric_card("PATIENT", p["name"], f"Age {p['age']}")
        with b:
            metric_card("ALLERGY DETAILS", "Added" if p["allergies"] else "Not provided", "For future safety review")
        with c:
            metric_card("CURRENT MEDICINES", "Added" if p["current_medicines"] else "Not provided", "For future safety review")
        st.info("Profile information is not currently used to alter or validate the AI prediction. The medicine-safety review is a separate planned feature.")

# ============================================================
# SYMPTOM ASSESSMENT PAGE
# ============================================================
elif page == "Symptom Assessment":
    if not st.session_state.patient_profile:
        st.warning("Please complete the patient profile before starting an assessment.")
        
        st.button("Go to patient profile", type="primary", on_click=navigate_to, args=("Patient Profile",))
            
    else:
        p = st.session_state.patient_profile
        st.markdown(f'<div class="panel"><div class="panel-title">Assessment for {p["name"]}</div><div class="panel-desc">Age {p["age"]} · Select every symptom that applies. This tool does not establish a diagnosis.</div></div>', unsafe_allow_html=True)
        st.write("")
        try:
            symptoms = load_symptoms()
            selected = st.multiselect(
                "Search symptoms",
                options=symptoms,
                default=[s for s in st.session_state.selected_symptoms if s in symptoms],
                format_func=lambda x: nice_name(x),
                placeholder="Start typing a symptom...",
                help="You can select more than one symptom.",
            )
            if selected != st.session_state.selected_symptoms:
                st.session_state.selected_symptoms = selected
                st.session_state.prediction_result = None
                st.session_state.last_assessed_symptoms = selected.copy()

            col_a, col_b = st.columns([1, 2])
            with col_a:
                metric_card("SELECTED SYMPTOMS", len(selected), "Current assessment")
            with col_b:
                if selected:
                    st.markdown("**Selected symptoms**")
                    st.write(" · ".join(nice_name(x) for x in selected))
                else:
                    st.caption("Your selected symptoms will appear here.")

            emergencies = check_emergency_symptoms(selected)
            if emergencies:
                st.error("Emergency warning: one or more selected symptoms may require immediate medical attention.")
                st.markdown("**Detected:** " + ", ".join(nice_name(x) for x in emergencies))
                st.warning("Please seek immediate medical attention. Do not wait for an AI prediction. In India, call 112 or visit the nearest emergency department.")

            run_col, clear_col = st.columns([3, 1])
            with run_col:
                assess = st.button("Run symptom assessment", type="primary", use_container_width=True, disabled=(len(selected) == 0))
            with clear_col:
                clear = st.button("Clear selection", use_container_width=True)
            if clear:
                st.session_state.selected_symptoms = []
                st.session_state.prediction_result = None
                st.session_state.last_assessed_symptoms = []
                st.rerun()
            if assess:
                with st.spinner("Analysing selected symptoms..."):
                    try:
                        st.session_state.prediction_result = predict_disease(selected)
                        st.session_state.last_assessed_symptoms = selected.copy()
                    except Exception as exc:
                        st.error(f"Prediction could not be completed: {exc}")

            result = st.session_state.prediction_result
            if result:
                disease = get_prediction_name(result).replace("_", " ").strip().lower()
                st.markdown("---")
                st.markdown('<div class="eyebrow">ASSESSMENT OUTPUT</div>', unsafe_allow_html=True)
                st.markdown(f"""
                <div class="result-banner">
                  <div class="result-label">Model-predicted condition</div>
                  <div class="result-name">{nice_name(disease)}</div>
                  <div class="small-muted">Research model output · Not a medical diagnosis</div>
                </div>
                """, unsafe_allow_html=True)
                st.write("")
                st.error("This AI-generated result is not a diagnosis. A qualified healthcare professional must assess symptoms and medical history.")
                st.markdown("#### About this condition")
                st.write(DISEASE_DESCRIPTIONS.get(disease, "An educational description is not available for this condition yet."))
                with st.expander("Medicine information associated with this condition"):
                    show_medicine_info(disease)
                st.caption("Do not start, stop or change any medicine based on this model output.")
                if st.button("Clear assessment result"):
                    st.session_state.prediction_result = None
                    st.rerun()
        except Exception as exc:
            st.error(f"Unable to load symptoms: {exc}")

# ============================================================
# DISEASE LIBRARY PAGE
# ============================================================
elif page == "Disease Library":
    st.markdown('<div class="page-sub">Browse the neurological conditions included in the research model. These descriptions are educational summaries, not diagnostic criteria.</div>', unsafe_allow_html=True)
    search = st.text_input("Search disease library", placeholder="Search by disease name...")
    filtered = [(name, desc) for name, desc in DISEASE_DESCRIPTIONS.items()
                if search.strip().lower() in name.lower() or search.strip().lower() in desc.lower()]
    st.write("")
    if filtered:
        for start in range(0, len(filtered), 2):
            cols = st.columns(2, gap="medium")
            for col, (name, desc) in zip(cols, filtered[start:start+2]):
                with col:
                    with st.container(border=True):
                        st.markdown(f"**{nice_name(name)}**")
                        st.markdown(f'<div class="small-muted" style="line-height:1.6">{desc}</div>', unsafe_allow_html=True)
    else:
        st.info("No matching conditions. Try a different search term.")

# ============================================================
# FOOTER
# ============================================================
st.markdown("---")
st.markdown(
    '<div style="display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;color:#8A98A8;font-size:11px;">'
    '<span>© Smart Patient · NeuroCare Assistant</span>'
    '<span>Educational research prototype · Not clinically validated</span>'
    '</div>',
    unsafe_allow_html=True,
)
