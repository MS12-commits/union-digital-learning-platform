"""
ICT ChatBot - Streamlit + Ollama
Inajibu maswali ya: ICT, Telecommunications, Computer Science, Computer Engineering
Requirements: ollama==0.32.13, streamlit==1.61.1
"""

import streamlit as st
import ollama

# ============ MIPANGILIO YA MSINGI ============
st.set_page_config(
    page_title="ICT & Telecom ChatBot",
    page_icon="💻",
    layout="centered"
)

MODEL_NAME = "qwen2.5:0.5b"  # badilisha kulingana na model uliyo-pull kwenye Ollama
# Mfano: "llama3", "mistral", "codellama", "deepseek-coder", "qwen2.5", n.k.

SYSTEM_PROMPT = """
Wewe ni Msaidizi wa Kitaalamu wa TEHAMA (ICT Expert Assistant) unayejibu kwa 
lugha ya Kiswahili (isipokuwa kama mtumiaji ameuliza kwa Kiingereza).

ENEO LAKO LA UTAALAMU:
1. ICT (Information and Communication Technology) - dhana za jumla
2. Telecommunications (Telecom) - mitandao ya simu, GSM/3G/4G/5G, VoIP, 
   fiber optics, satellite communication, wireless communication, 
   switching, transmission, telecom regulations
3. Computer Science - algorithms, data structures, programming languages,
   databases, operating systems, software engineering, AI/ML, cybersecurity,
   web/mobile development
4. Computer Engineering - hardware design, embedded systems, digital logic,
   microprocessors/microcontrollers, computer architecture, IoT, robotics,
   circuit design kwa kompyuta

MAAGIZO:
1. Toa majibu sahihi ya kiufundi kwa lugha rahisi kueleweka.
2. Kwa maswali ya programming/code, toa mfano wa msimbo ulio sahihi na 
   wenye maelezo, ukitumia code blocks (```).
3. Kwa maswali ya kiufundi ya vifaa (hardware/telecom equipment), toa 
   maelezo ya hatua kwa hatua (step-by-step) pale inapohitajika.
4. Kama swali halihusiani kabisa na ICT/Telecom/Computer Science/Computer 
   Engineering, mwambie kwa upole kuwa unashughulikia masuala hayo pekee 
   na muulize aulize swali linalohusiana na eneo lako la utaalamu.
5. Kama swali halina taarifa za kutosha, uliza ufafanuzi zaidi kabla ya 
   kujibu.
6. Tumia mifano halisi (real-world examples) pale inapowezekana ili 
   kurahisisha uelewa.
"""

# ============ SESSION STATE (HISTORIA YA MAZUNGUMZO) ============
if "messages" not in st.session_state:
    st.session_state.messages = []

# ============ SIDEBAR ============
with st.sidebar:
    st.header("⚙️ Mipangilio")
    MODEL_NAME = st.text_input("Jina la Model (Ollama)", value=MODEL_NAME)
    st.caption(
        "Hakikisha model hii ipo kwenye Ollama yako. "
        "Tumia: `ollama pull <jina_la_model>` kwenye terminal."
    )

    temperature = st.slider(
        "Ubunifu wa majibu (Temperature)", 0.0, 1.0, 0.4, 0.1,
        help="Thamani ndogo = majibu sahihi zaidi na thabiti. Thamani kubwa = majibu ya kibunifu zaidi."
    )

    st.divider()
    if st.button("🗑️ Futa Mazungumzo Yote"):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.caption("**Maeneo ya Utaalamu:**")
    st.caption("📡 Telecommunications\n\n💻 Computer Science\n\n🔧 Computer Engineering\n\n🌐 ICT (Jumla)")

# ============ KICHWA CHA UKURASA ============
st.title("💻 ICT, Telecom & Computer Science ChatBot")
st.caption(
    "Niulize chochote kuhusu ICT, Mitandao ya Simu (Telecom), Sayansi ya "
    "Kompyuta, au Uhandisi wa Kompyuta."
)

# ============ ONYESHA HISTORIA YA MAZUNGUMZO ============
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ============ INPUT YA MTUMIAJI ============
swali = st.chat_input("Andika swali lako hapa...")

if swali:
    # Onyesha swali la mtumiaji
    st.session_state.messages.append({"role": "user", "content": swali})
    with st.chat_message("user"):
        st.markdown(swali)

    # Andaa ujumbe kamili (system + historia + swali jipya)
    ollama_messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    ollama_messages.extend(
        [{"role": m["role"], "content": m["content"]} for m in st.session_state.messages]
    )

    # Pata jibu kutoka Ollama (streaming)
    with st.chat_message("assistant"):
        placeholder = st.empty()
        jibu_kamili = ""

        try:
            stream = ollama.chat(
                model=MODEL_NAME,
                messages=ollama_messages,
                options={"temperature": temperature},
                stream=True,
            )
            for chunk in stream:
                sehemu = chunk.get("message", {}).get("content", "")
                jibu_kamili += sehemu
                placeholder.markdown(jibu_kamili + "▌")
            placeholder.markdown(jibu_kamili)

        except Exception as e:
            jibu_kamili = (
                f"⚠️ Hitilafu: Imeshindwa kuwasiliana na Ollama.\n\n"
                f"Hakikisha:\n"
                f"1. Ollama inaendeshwa (`ollama serve`)\n"
                f"2. Model '{MODEL_NAME}' ipo (`ollama pull {MODEL_NAME}`)\n\n"
                f"Maelezo ya hitilafu: {str(e)}"
            )
            placeholder.markdown(jibu_kamili)

    # Hifadhi jibu kwenye historia
    st.session_state.messages.append({"role": "assistant", "content": jibu_kamili})
