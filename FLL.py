import streamlit as st
from PIL import Image
import google.generativeai as genai
import datetime

# ==========================================
# ⚙️ НАСТРОЙКА СТРАНИЦЫ И ТЕМЫ
# ==========================================
# Мы настраиваем конфигурацию страницы ПЕРВОЙ КОМАНДОЙ
st.set_page_config(
    page_title="Сириус | ИИ-Археолог", 
    page_icon="🏺", 
    layout="wide" 
)

# ==========================================
# 🔑 НАСТРОЙКА API И ПАМЯТИ
# ==========================================
# ВСТАВЬ СВОЙ НОВЫЙ КЛЮЧ СЮДА (сотри старый AIzaSy...)
GEMINI_API_KEY = "AIzaSyD3csrm_JEO-x-q3C04KHt60PU2Sb0Xby8" 

# Создаем «память» сайта для истории находок
if 'history' not in st.session_state:
    st.session_state.history = []

# ==========================================
# 🎨🎨 ДИЗАЙН И ФИОЛЕТОВАЯ ТЕМА (CSS) 🎨🎨
# ==========================================
st.markdown(
    """
    <style>
    /* 1. Общий фон страницы - белый/светло-серый */
    .stApp {
        background-color: #f9f9fc;
    }

    /* 2. Настройка сайдбара (боковой панели) - ФИОЛЕТОВЫЙ */
    section[data-testid="stSidebar"] {
        background-color: #5d2b85; /* Глубокий фиолетовый */
        color: white;
    }
    
    /* Текст в сайдбаре - белый */
    section[data-testid="stSidebar"] h1, 
    section[data-testid="stSidebar"] p, 
    section[data-testid="stSidebar"] div,
    section[data-testid="stSidebar"] caption {
        color: white !important;
    }
    
    /* 3. Основные заголовки и текст - ФИОЛЕТОВЫЙ/ЧЕРНЫЙ */
    h1, h2, h3, .stSubheader, .stHeader {
        color: #5d2b85 !important;
    }
    
    /* 4. КНОПКА (primary) - Фиолетовая с белым текстом */
    div.stButton > button:first-child {
        background-color: #7b42aa; /* Светлее фиолетовый */
        color: white;
        border-radius: 20px;
        border: none;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
    }
    
    div.stButton > button:first-child:hover {
        background-color: #5d2b85; /* Темнее при наведении */
        box-shadow: 0 6px 12px rgba(0,0,0,0.15);
    }

    /* 5. КАРТОЧКИ (контейнеры с бордером) - БЕЛЫЕ С ТЕНЬЮ */
    .stColumn > div > div[data-testid="stVerticalBlock"] > div[data-testid="stContainer"] {
        background-color: white;
        border: 1px solid #e1e1e8;
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.05);
    }
    
    /* 6. ВКЛАДКИ (Tabs) - Стильные, фиолетовые */
    button[data-testid="stBaseButton-secondaryFormSubmit"] {
        border-radius: 10px;
    }
    .stTabs [data-baseweb="tab-highlight-active"] {
        background-color: #7b42aa !important;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ==========================================
# 📱 БОКОВАЯ ПАНЕЛЬ (ФИОЛЕТОВАЯ)
# ==========================================
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/a/a7/FIRST_Lego_League_logo.svg/512px-FIRST_Lego_League_logo.svg.png", width=150)
    st.title("🚀 Команда «Сириус»")
    st.markdown("**Инновационный проект FLL**")
    st.divider()
    st.markdown("### 💡 Как это работает?")
    st.info("1. Загрузите фото посуды.\n2. ИИ проанализирует форму и узоры.\n3. Получите историческую справку!")
    st.divider()
    st.caption("© 2026 Сириус. Фиолетовая версия.")

# ==========================================
# 🖥️ ОСНОВНОЙ ЭКРАН И ВКЛАДКИ
# ==========================================
st.title("🏺 ИИ-Анализатор археологических находок")

# Создаем вкладки для навигации
tab1, tab2, tab3 = st.tabs(["🔍 Анализ артефакта", "📚 Журнал находок", "🏆 О проекте"])

# --- ВКЛАДКА 1: АНАЛИЗ ---
with tab1:
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        st.subheader("📸 Загрузка фотографии")
        source_option = st.radio("Источник изображения:", ("Файл с устройства", "Камера"), horizontal=True)
        image = None
        
        if source_option == "Файл с устройства":
            uploaded_file = st.file_uploader("Выберите фото (JPG, PNG)...", type=["jpg", "jpeg", "png"])
            if uploaded_file:
                image = Image.open(uploaded_file)
        else:
            camera_file = st.camera_input("Сделайте снимок находки")
            if camera_file:
                image = Image.open(camera_file)
                
        if image:
            # Карточка для фото
            with st.container(border=True):
                st.image(image, caption="Объект готов к анализу", use_container_width=True)
            
    with col2:
        st.subheader("🔬 Результаты ИИ-экспертизы")
        if image:
            if st.button("✨ Начать сканирование", type="primary", use_container_width=True):
                if GEMINI_API_KEY == "ВАШ_НОВЫЙ_ЧИСТЫЙ_КЛЮЧ_AIzaSy..." or GEMINI_API_KEY == "":
                    st.error("🚨 ВСТАВЬТЕ СВОЙ НОВЫЙ API-КЛЮЧ В КОД (в строку 17)!")
                else:
                    with st.spinner("⏳ ИИ анализирует форму, материал и узоры..."):
                        try:
                            # НАДЁЖНАЯ НАСТРОЙКА КЛЮЧА
                            genai.configure(api_key=GEMINI_API_KEY)
                            
                            # Вызов нейросети (работаем с бесплатной 1.5-flash)
                            model = genai.GenerativeModel('gemini-1.5-flash-latest')
                            prompt = """
                            Ты эксперт-археолог и историк. Составь подробный отчет об этой посуде или артефакте на фото.
                            Используй четкую структуру с эмодзи:
                            * **🏺 Тип предмета:** (что это за сосуд, горшок, амфора)
                            * **📅 Эпоха и регион:** (примерное время создания, век, цивилизация)
                            * **💡 Назначение:** (для чего использовалась)
                            * **📜 История:** (расскажи интересные факты)
                            """
                            response = model.generate_content([prompt, image])
                            
                            st.success("✅ Анализ успешно завершен!")
                            
                            # Вывод результата в красивой БЕЛОЙ рамке
                            with st.container(border=True):
                                st.markdown(response.text)
                            
                            # Сохраняем в историю
                            time_now = datetime.datetime.now().strftime("%H:%M:%S")
                            st.session_state.history.append({"date": time_now, "result": response.text})
                            
                            st.download_button(
                                label="📥 Скачать отчет (TXT)",
                                data=response.text,
                                file_name=f"report_{time_now}.txt",
                                mime="text/plain",
                                use_container_width=True
                            )
                            
                        except Exception as e:
                            st.error(f"Ошибка ИИ: {e}")
        else:
            st.info("👈 Загрузите фотографию в левой панели, чтобы запустить искусственный интеллект.")

# --- ВКЛАДКА 2: ЖУРНАЛ НАХОДОК ---
with tab2:
    st.subheader("📚 Журнал ваших исследований")
    if len(st.session_state.history) == 0:
        st.write("Вы еще не проанализировали ни одной находки.")
    else:
        for item in reversed(st.session_state.history): 
            with st.expander(f"Исследование от {item['date']}", expanded=False):
                # Карточка внутри истории
                with st.container(border=True):
                    st.markdown(item['result'])

# --- ВКЛАДКА 3: О ПРОЕКТЕ ---
with tab3:
    st.subheader("Команда «Сириус»: Инновации в изучении прошлого 🚀")
    # Красивая метрика в фиолетовых цветах
    st.metric(label="Движок нейросети", value="Gemini 1.5 Flash", delta="Бесплатный тариф")
