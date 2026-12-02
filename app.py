import streamlit as st
from groq import Groq
from datetime import date, datetime
import math
import html
from urllib.parse import quote

# =========================================================
# BIRTHDAY RADIO
# =========================================================

st.set_page_config(
    page_title="BIRTHDAY RADIO",
    page_icon="📻",
    layout="wide",
    initial_sidebar_state="collapsed",
)

MODEL_NAME = "openai/gpt-oss-20b"

# ---------- Design ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Noto+Sans+KR:wght@300;400;500;600;700&display=swap');

:root { --ink:#202027; --muted:#92919d; }
html, body, [class*="css"] { font-family:'DM Sans','Noto Sans KR',sans-serif; }
.stApp {
  background:
    radial-gradient(ellipse at 15% 10%,#f5f1ff 0%,transparent 40%),
    radial-gradient(ellipse at 85% 75%,#e4e5f5 0%,transparent 42%),
    linear-gradient(135deg,#e8e7f1,#e1e2ee 55%,#efedf5);
  color:var(--ink);
}
header[data-testid="stHeader"] { background:transparent; }
#MainMenu, footer { visibility:hidden; }
.block-container { max-width:1180px; padding-top:2.5rem; padding-bottom:5rem; }
.eyebrow { font-size:10px; font-weight:700; letter-spacing:3px; color:#92909f; text-transform:uppercase; }
.hero-title { font-size:clamp(44px,6vw,76px); font-weight:800; line-height:.98; letter-spacing:-4px; margin:18px 0 12px; color:#202027; }
.hero-subtitle { color:#92919d; font-size:16px; line-height:1.7; }
.glass-card {
  background:rgba(255,255,255,.69); border:1px solid rgba(255,255,255,.85);
  border-radius:27px; padding:30px; box-shadow:0 18px 55px rgba(92,85,125,.07);
  backdrop-filter:blur(18px);
}
.section-label { font-size:10px; letter-spacing:2px; font-weight:700; color:#9997a5; margin-bottom:10px; }
.frequency { font-size:clamp(48px,7vw,76px); font-weight:800; letter-spacing:-4px; line-height:1; color:#292832; }
.frequency-unit { font-size:16px; color:#9997a5; letter-spacing:0; font-weight:500; }
.broadcast-title { font-size:clamp(30px,4vw,46px); font-weight:800; letter-spacing:-2px; line-height:1.12; }
.broadcast-text { color:#55535e; font-size:15px; line-height:1.95; white-space:pre-wrap; }
.track-card { background:rgba(255,255,255,.72); border:1px solid rgba(255,255,255,.9); border-radius:20px; padding:20px; margin-bottom:12px; box-shadow:0 8px 25px rgba(90,85,120,.045); }
.track-number { font-size:11px; font-weight:700; color:#aaa8b5; letter-spacing:1.5px; }
.track-title { font-size:19px; font-weight:700; color:#292832; }
.track-artist { font-size:13px; color:#9997a5; }
.track-description { font-size:13px; color:#666471; line-height:1.7; margin-top:12px; }
.message-card { background:linear-gradient(135deg,rgba(255,255,255,.85),rgba(245,242,255,.85)); border:1px solid white; border-radius:25px; padding:32px; box-shadow:0 15px 45px rgba(90,85,120,.06); }
.disc {
  width:210px; height:210px; border-radius:50%; margin:0 auto;
  background:repeating-radial-gradient(circle at center,#292831 0px,#292831 2px,#34333d 3px,#292831 5px);
  border:7px solid rgba(255,255,255,.8); box-shadow:0 18px 35px rgba(40,35,60,.20);
  display:flex; align-items:center; justify-content:center; position:relative;
  animation: spin 14s linear infinite;
}
.disc:before { content:""; position:absolute; width:65px; height:65px; border-radius:50%; background:linear-gradient(135deg,#f2f0f7,#c7c5d2); border:4px solid #aaa8b5; }
.disc:after { content:""; position:absolute; width:7px; height:7px; border-radius:50%; background:#33323a; }
@keyframes spin { to { transform:rotate(360deg); } }
.wave-caption { text-align:center; color:#aaa8b5; font-size:10px; letter-spacing:2px; margin-top:12px; }
div[data-testid="stTextInput"] input { background:rgba(255,255,255,.85); border:1px solid rgba(255,255,255,.95); border-radius:15px; padding:15px 17px; color:#292832; font-size:17px; }
div[data-testid="stTextInput"] input:focus { border-color:#aaa5ca; box-shadow:0 0 0 2px rgba(170,165,202,.15); }
.stButton>button, .stFormSubmitButton>button {
  width:100%; border:1px solid rgba(255,255,255,.95); border-radius:16px; height:52px;
  background:linear-gradient(135deg,#fff,#eeedf5); color:#292832; font-size:14px; font-weight:700;
  box-shadow:0 7px 20px rgba(70,65,100,.08); transition:all .2s ease;
}
.stButton>button:hover, .stFormSubmitButton>button:hover { border-color:#c4bfdc; background:white; transform:translateY(-2px); }
hr { border-color:rgba(160,155,180,.17); }
a { color:#77738f !important; text-decoration:none !important; font-size:12px; }
@media(max-width:700px) { .block-container{padding:1.2rem 1rem 3rem} .glass-card{padding:22px} .disc{width:160px;height:160px} }
</style>
""", unsafe_allow_html=True)

# ---------- Song pool: real released tracks, chosen deterministically ----------
SEASON_SONGS = {
    "봄": [
        {"title":"Spring Day","artist":"BTS","reason":"그리움과 기다림이 느껴지는 따뜻한 봄의 분위기"},
        {"title":"Love Lee","artist":"AKMU","reason":"산뜻하고 가벼운 봄날의 설렘"},
        {"title":"Bloom","artist":"Troye Sivan","reason":"새로운 시작과 피어나는 감정"},
        {"title":"Every Summertime","artist":"NIKI","reason":"햇살처럼 부드럽고 로맨틱한 분위기"},
    ],
    "여름": [
        {"title":"Cool With You","artist":"NewJeans","reason":"시원하고 몽환적인 여름의 무드"},
        {"title":"Sunset Lover","artist":"Petit Biscuit","reason":"해 질 무렵의 여유로운 전자음악"},
        {"title":"The Weekend","artist":"SZA","reason":"느긋하고 감각적인 여름밤의 분위기"},
        {"title":"Tinnitus","artist":"TOMORROW X TOGETHER","reason":"리듬감 있고 자유로운 여름의 에너지"},
    ],
    "가을": [
        {"title":"Ditto","artist":"NewJeans","reason":"아련하고 빈티지한 청춘의 기억"},
        {"title":"505","artist":"Arctic Monkeys","reason":"쓸쓸하고 깊은 여운이 남는 분위기"},
        {"title":"Somewhere Only We Know","artist":"Keane","reason":"오래된 추억을 떠올리게 하는 따뜻한 감성"},
        {"title":"The Night We Met","artist":"Lord Huron","reason":"가을밤과 어울리는 몽환적인 그리움"},
    ],
    "겨울": [
        {"title":"Winter Bear","artist":"V","reason":"고요하고 포근한 겨울밤의 분위기"},
        {"title":"Snowman","artist":"Sia","reason":"차갑지만 따뜻한 겨울의 감정"},
        {"title":"Everything Goes On","artist":"Porter Robinson","reason":"잔잔한 위로와 희망이 담긴 사운드"},
        {"title":"Blue Hour","artist":"TOMORROW X TOGETHER","reason":"해가 지기 직전의 몽환적인 빛"},
    ],
}

NUMBER_SONGS = [
    {"title":"4 Walls","artist":"f(x)","keyword":"FOUR","reason":"생일 숫자 4와 곡 제목의 직접적인 연결"},
    {"title":"11:11","artist":"TAEYEON","keyword":"ELEVEN","reason":"시간과 숫자 11에서 출발한 연결"},
    {"title":"Seven","artist":"Jung Kook","keyword":"SEVEN","reason":"숫자 7이 가진 리듬감과 상징성"},
    {"title":"505","artist":"Arctic Monkeys","keyword":"505","reason":"숫자 조합 자체가 곡 제목이 되는 연결"},
    {"title":"One More Time","artist":"Daft Punk","keyword":"ONE","reason":"숫자 1에서 시작하는 반복과 리듬의 이미지"},
    {"title":"1999","artist":"Charli XCX & Troye Sivan","keyword":"YEAR","reason":"연도를 음악적 키워드로 연결"},
    {"title":"24K Magic","artist":"Bruno Mars","keyword":"24","reason":"숫자 24와 반짝이는 팝의 이미지"},
]

MOOD_SONGS = [
    {"title":"Sweet Disposition","artist":"The Temper Trap","reason":"새로운 하루를 시작하는 듯한 벅찬 사운드"},
    {"title":"Midnight City","artist":"M83","reason":"도시의 밤과 신스 사운드가 어우러지는 분위기"},
    {"title":"After Dark","artist":"Mr.Kitty","reason":"밤의 감정과 몽환적인 신스 사운드"},
    {"title":"Somebody Else","artist":"The 1975","reason":"도시적이고 쓸쓸한 팝 사운드"},
    {"title":"The Less I Know The Better","artist":"Tame Impala","reason":"리드미컬하고 감각적인 사이키델릭 팝"},
    {"title":"Everything I Wanted","artist":"Billie Eilish","reason":"조용하지만 깊은 감정이 담긴 음악"},
]

def get_season(month):
    if month in (3, 4, 5): return "봄"
    if month in (6, 7, 8): return "여름"
    if month in (9, 10, 11): return "가을"
    return "겨울"

def get_birthday_info(birthday):
    digits = [int(x) for x in birthday.strftime("%Y%m%d")]
    digit_sum = sum(digits)
    frequency = (881 + ((digit_sum * 17 + birthday.day * 3) % 199)) / 10
    return {
        "season": get_season(birthday.month),
        "digit_sum": digit_sum,
        "frequency": frequency,
        "birthday": birthday.strftime("%Y-%m-%d"),
    }

def select_songs(birthday, info):
    season_pool = SEASON_SONGS[info["season"]]
    seasonal = dict(season_pool[(birthday.day + birthday.month) % len(season_pool)])
    number = dict(NUMBER_SONGS[int(birthday.strftime("%Y%m%d")) % len(NUMBER_SONGS)])
    mood = dict(MOOD_SONGS[(info["digit_sum"] + birthday.day) % len(MOOD_SONGS)])
    selected = [
        {**seasonal, "category":"SEASONAL FREQUENCY", "category_kr":"계절의 주파수"},
        {**number, "category":"NUMBER IN SOUND", "category_kr":"숫자가 선택한 노래"},
        {**mood, "category":"LATE NIGHT SELECTION", "category_kr":"오늘의 마지막 선곡"},
    ]
    # 중복 방지
    used = set()
    for i, song in enumerate(selected):
        if song["title"] in used:
            replacement = next(s for s in MOOD_SONGS if s["title"] not in used)
            selected[i] = {**replacement, "category":"LATE NIGHT SELECTION", "category_kr":"오늘의 마지막 선곡"}
        used.add(selected[i]["title"])
    return selected

def make_waveform(seed):
    points = []
    for x in range(0, 701, 5):
        y = 32 + math.sin((x + seed * 7) * .035) * 10 + math.sin((x + seed * 3) * .071) * 6 + math.sin((x + seed) * .013) * 4
        points.append(f"{x},{y:.2f}")
    return " ".join(points)

def generate_broadcast(client, birthday, info, songs):
    song_data = [
        {"title":s["title"], "artist":s["artist"], "category":s["category_kr"], "selection_reason":s["reason"]}
        for s in songs
    ]
    prompt = f"""
너는 감각적인 음악 라디오 방송국의 DJ이자 에디터다.
사용자의 생일을 바탕으로 BIRTHDAY RADIO 방송을 구성해라.

생년월일: {info['birthday']}
계절: {info['season']}
생일 숫자 합: {info['digit_sum']}
가상 주파수: {info['frequency']} MHz

이미 선정된 실제 발매곡:
{song_data}

규칙:
- 제공된 세 곡의 제목과 아티스트를 절대로 바꾸지 마라.
- 새로운 곡을 추가하거나 존재하지 않는 곡을 만들지 마라.
- 운세나 사주처럼 단정하지 마라.
- 세련되고 차분한 음악 라디오의 분위기를 유지해라.
- 한국어로 작성하고, 간결하고 감각적인 문장을 사용해라.
- 방송 메시지는 개인에게 보내는 짧은 편지처럼 작성해라.
- 전체 응답은 짧게 작성해라. 각 곡 소개는 한 문장, 오프닝은 2~3문장, 마지막 메시지는 3문장으로 제한해라.
- JSON의 모든 키를 빠짐없이 채우고, JSON 바깥에는 어떤 문장도 쓰지 마라.

다음 JSON 형식으로만 응답해라:
{{
  "station_name":"라디오 방송국 이름",
  "broadcast_title":"오늘의 방송 제목",
  "tagline":"방송을 대표하는 짧은 문장",
  "opening":"DJ 오프닝 멘트 2~3문장",
  "track_descriptions":["첫 곡 소개 한 문장","두 번째 곡 소개 한 문장","세 번째 곡 소개 한 문장"],
  "closing_message":"청취자에게 보내는 마지막 메시지 3문장"
}}
"""
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role":"system","content":"You are a creative radio DJ and music editor. Return valid JSON only."},
            {"role":"user","content":prompt},
        ],
        response_format={"type":"json_object"},
        temperature=0.85,
        max_completion_tokens=4096,
    )
    return response.choices[0].message.content

def get_api_key():
    try:
        return st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        return ""

# ---------- Header and input ----------
st.markdown("""
<div style="display:flex;justify-content:space-between;align-items:center;">
  <div class="eyebrow">PERSONAL MUSIC BROADCAST</div>
  <div class="eyebrow">VOL. 001 · ON AIR</div>
</div>
""", unsafe_allow_html=True)

left, right = st.columns([1.05, .95], gap="large")

with left:
    st.markdown("""
    <div class="glass-card" style="min-height:510px;display:flex;flex-direction:column;justify-content:space-between;">
      <div>
        <div class="eyebrow">A RADIO MADE FOR YOU</div><div style="height:35px"></div>
        <div class="disc"></div><div class="wave-caption">YOUR OWN FREQUENCY</div>
      </div>
      <div>
        <div class="hero-title">Birthday<br>Radio.</div>
        <div class="hero-subtitle">Every date has its own frequency.<br>Tune in to the day you were born.</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

with right:
    st.markdown("""
    <div class="glass-card" style="min-height:220px;">
      <div class="eyebrow">START YOUR BROADCAST</div><div style="height:25px"></div>
      <div style="font-size:34px;font-weight:800;letter-spacing:-1.5px;">When were<br>you born?</div>
      <div style="color:#9997a5;font-size:14px;margin-top:12px;line-height:1.7;">Enter your birthday and discover<br>your personal radio station.</div>
    </div>
    """, unsafe_allow_html=True)

    # API key는 입력 폼 바깥에 두어 Streamlit rerun 시 값이 유지되게 함
    api_key = get_api_key()
    if not api_key:
        api_key = st.text_input("GROQ API KEY", type="password", placeholder="gsk_...")

    with st.form("birthday_form"):
        birthday_input = st.text_input("DATE OF BIRTH", placeholder="YYYYMMDD  ·  예: 20050504", max_chars=8)
        submitted = st.form_submit_button("Tune In  →")

    st.caption("1970.01.01 — TODAY · 숫자 8자리로 입력해 주세요.")

# ---------- Generate ----------
if submitted:
    if not birthday_input or not birthday_input.isdigit() or len(birthday_input) != 8:
        st.error("생년월일을 YYYYMMDD 형식의 숫자 8자리로 입력해 주세요.")
    else:
        try:
            birthday = datetime.strptime(birthday_input, "%Y%m%d").date()
            if birthday < date(1970, 1, 1):
                st.error("1970년 1월 1일 이후의 날짜를 입력해 주세요.")
            elif birthday > date.today():
                st.error("미래 날짜는 입력할 수 없습니다.")
            elif not api_key:
                st.error("Groq API Key를 입력하거나 Streamlit Secrets에 등록해 주세요.")
            else:
                with st.spinner("Finding your frequency..."):
                    info = get_birthday_info(birthday)
                    songs = select_songs(birthday, info)
                    client = Groq(api_key=api_key)
                    raw = generate_broadcast(client, birthday, info, songs)
                    broadcast = __import__("json").loads(raw)
                    st.session_state["birthday_radio_result"] = {
                        "info":info, "songs":songs, "broadcast":broadcast
                    }
        except ValueError:
            st.error("올바른 날짜인지 확인해 주세요. 예: 20050504")
        except Exception as e:
            st.error(f"방송을 생성하지 못했어요: {e}")

# ---------- Results ----------
if "birthday_radio_result" in st.session_state:
    result = st.session_state["birthday_radio_result"]
    info, songs, broadcast = result["info"], result["songs"], result["broadcast"]

    st.write("")
    st.markdown("---")
    st.markdown('<div class="eyebrow">NOW TUNING · YOUR PERSONAL FREQUENCY</div>', unsafe_allow_html=True)

    freq_left, freq_right = st.columns([1.1, .9], gap="large")
    with freq_left:
        st.markdown(f"""
        <div style="padding:30px 5px;">
          <div class="section-label">YOUR BIRTHDAY FREQUENCY</div>
          <div class="frequency">{info['frequency']:.1f} <span class="frequency-unit">MHz</span></div>
          <div style="color:#92919d;font-size:13px;margin-top:12px;">{info['birthday']} · {info['season']} season</div>
          <div style="margin-top:28px;color:#92919d;font-size:11px;letter-spacing:2px;">{html.escape(broadcast.get('station_name','BIRTHDAY RADIO'))}</div>
        </div>
        """, unsafe_allow_html=True)
    with freq_right:
        wave = make_waveform(info["digit_sum"])
        st.markdown(f"""
        <div class="glass-card" style="padding:25px 20px;margin-top:10px;">
          <div class="section-label">SIGNAL VISUALIZATION</div>
          <svg viewBox="0 0 700 65" width="100%" height="75">
            <polyline points="{wave}" fill="none" stroke="#77738f" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
          <div style="display:flex;justify-content:space-between;color:#aaa8b5;font-size:9px;letter-spacing:1px;"><span>LOW</span><span>HIGH</span></div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.markdown(f"""
    <div class="glass-card">
      <div class="eyebrow">ON AIR · {html.escape(broadcast.get('station_name','BIRTHDAY RADIO'))}</div>
      <div style="height:18px"></div>
      <div class="broadcast-title">{html.escape(broadcast.get('broadcast_title','Your Birthday Broadcast'))}</div>
      <div style="color:#9997a5;margin-top:12px;font-size:14px;">{html.escape(broadcast.get('tagline','A little music for your day.'))}</div>
      <hr style="margin:25px 0;border:0;border-top:1px solid rgba(150,145,170,.2);">
      <div class="section-label">OPENING MESSAGE</div>
      <div class="broadcast-text">{html.escape(broadcast.get('opening',''))}</div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.markdown("""
    <div class="eyebrow">THE SOUNDTRACK OF YOUR DATE</div>
    <div style="font-size:34px;font-weight:800;letter-spacing:-1.5px;margin-top:8px;">Three songs for you.</div>
    <div style="font-size:13px;color:#92919d;margin-top:8px;">Three different sounds, one personal broadcast.</div>
    """, unsafe_allow_html=True)

    descriptions = broadcast.get("track_descriptions", [])
    for index, song in enumerate(songs):
        description = descriptions[index] if index < len(descriptions) else song["reason"]
        spotify_url = "https://open.spotify.com/search/" + quote(f"{song['title']} {song['artist']}")
        st.markdown(f"""
        <div class="track-card">
          <div class="track-number">TRACK {index+1:02d} · {html.escape(song['category'])}</div>
          <div style="height:9px"></div>
          <div class="track-title">{html.escape(song['title'])}</div>
          <div class="track-artist">{html.escape(song['artist'])}</div>
          <div class="track-description">{html.escape(description)}</div>
          <div style="margin-top:12px"><a href="{spotify_url}" target="_blank">LISTEN ON SPOTIFY ↗</a></div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.markdown(f"""
    <div class="eyebrow">BEFORE WE SIGN OFF</div>
    <div style="font-size:34px;font-weight:800;letter-spacing:-1.5px;margin-top:8px;">A message to you.</div>
    <div class="message-card" style="margin-top:16px;">
      <div class="eyebrow">FINAL BROADCAST · {info['birthday']}</div>
      <div style="height:20px"></div>
      <div class="broadcast-text">{html.escape(broadcast.get('closing_message',''))}</div>
      <div style="height:25px"></div>
      <div style="font-size:12px;color:#9997a5;letter-spacing:1px;">WITH LOVE, YOUR BIRTHDAY RADIO.</div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    if st.button("↻  Listen to another birthday"):
        del st.session_state["birthday_radio_result"]
        st.rerun()

    st.markdown('<div style="text-align:center;margin-top:45px;color:#aaa8b5;font-size:10px;letter-spacing:2px;">BIRTHDAY RADIO · END OF TRANSMISSION</div>', unsafe_allow_html=True)
