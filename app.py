import streamlit as st
from groq import Groq
from datetime import date, datetime
import math
import html
import json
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

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Noto+Sans+KR:wght@300;400;500;600;700&display=swap');
:root { --ink:#202027; --muted:#92919d; }
html, body, [class*="css"] { font-family:'DM Sans','Noto Sans KR',sans-serif; }
.stApp {
  background: radial-gradient(ellipse at 15% 10%,#f5f1ff 0%,transparent 40%),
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
.glass-card { background:rgba(255,255,255,.69); border:1px solid rgba(255,255,255,.85); border-radius:27px; padding:30px; box-shadow:0 18px 55px rgba(92,85,125,.07); backdrop-filter:blur(18px); }
.section-label { font-size:10px; letter-spacing:2px; font-weight:700; color:#9997a5; margin-bottom:10px; }
.frequency { font-size:clamp(48px,7vw,76px); font-weight:800; letter-spacing:-4px; line-height:1; color:#292832; }
.frequency-unit { font-size:16px; color:#9997a5; letter-spacing:0; font-weight:500; }
.broadcast-title { font-size:clamp(30px,4vw,46px); font-weight:800; letter-spacing:-2px; line-height:1.12; }
.broadcast-text { color:#55535e; font-size:15px; line-height:1.95; white-space:pre-wrap; }
.track-card { background:rgba(255,255,255,.72); border:1px solid rgba(255,255,255,.9); border-radius:20px; padding:20px; margin-bottom:12px; box-shadow:0 8px 25px rgba(90,85,120,.045); }
.track-number { font-size:11px; font-weight:700; color:#aaa8b5; letter-spacing:1.5px; }
.track-title { font-size:19px; font-weight:700; color:#292832; }
.track-artist { font-size:13px; color:#9997a5; }
.track-description { font-size:13px; color:#666471; line-height:1.8; margin-top:12px; }
.message-card { background:linear-gradient(135deg,rgba(255,255,255,.85),rgba(245,242,255,.85)); border:1px solid white; border-radius:25px; padding:32px; box-shadow:0 15px 45px rgba(90,85,120,.06); }
.disc { width:210px; height:210px; border-radius:50%; margin:0 auto; background:repeating-radial-gradient(circle at center,#292831 0px,#292831 2px,#34333d 3px,#292831 5px); border:7px solid rgba(255,255,255,.8); box-shadow:0 18px 35px rgba(40,35,60,.20); display:flex; align-items:center; justify-content:center; position:relative; animation:spin 8s linear infinite; }
.disc:before { content:""; position:absolute; width:65px; height:65px; border-radius:50%; background:linear-gradient(135deg,#f2f0f7,#c7c5d2); border:4px solid #aaa8b5; }
.disc:after { content:""; position:absolute; width:7px; height:7px; border-radius:50%; background:#33323a; }
@keyframes spin { to { transform:rotate(360deg); } }
.wave-caption { text-align:center; color:#aaa8b5; font-size:10px; letter-spacing:2px; margin-top:12px; }
.wave-bars { height:25px; display:flex; align-items:center; justify-content:center; gap:4px; margin:13px auto 0; }
.wave-bars span { display:block; width:3px; height:7px; border-radius:5px; background:#aaa5c8; opacity:.8; transform-origin:center; animation:wave 850ms ease-in-out infinite alternate; }
.wave-bars span:nth-child(3n) { animation-duration:620ms; }
.wave-bars span:nth-child(3n + 1) { animation-duration:1050ms; }
.wave-bars span:nth-child(4n) { animation-delay:-420ms; }
@keyframes wave { from { transform:scaleY(.45); opacity:.45; } to { transform:scaleY(2.5); opacity:1; } }
.onair { display:inline-flex; align-items:center; gap:7px; }
.onair-dot { width:7px; height:7px; border-radius:50%; background:#b48cae; box-shadow:0 0 0 0 rgba(180,140,174,.55); animation:onair-pulse 1.6s infinite; }
@keyframes onair-pulse { 0% { box-shadow:0 0 0 0 rgba(180,140,174,.5); } 70% { box-shadow:0 0 0 7px rgba(180,140,174,0); } 100% { box-shadow:0 0 0 0 rgba(180,140,174,0); } }
div[data-testid="stTextInput"] input { background:rgba(255,255,255,.85); border:1px solid rgba(255,255,255,.95); border-radius:15px; padding:15px 17px; color:#292832; font-size:17px; }
div[data-testid="stTextInput"] input:focus { border-color:#aaa5ca; box-shadow:0 0 0 2px rgba(170,165,202,.15); }
.stButton>button, .stFormSubmitButton>button { width:100%; border:1px solid rgba(255,255,255,.95); border-radius:16px; height:52px; background:linear-gradient(135deg,#fff,#eeedf5); color:#292832; font-size:14px; font-weight:700; box-shadow:0 7px 20px rgba(70,65,100,.08); transition:all .2s ease; }
.stButton>button:hover, .stFormSubmitButton>button:hover { border-color:#c4bfdc; background:white; transform:translateY(-2px); }
hr { border-color:rgba(160,155,180,.17); }
a { color:#77738f !important; text-decoration:none !important; font-size:12px; }
@media(max-width:700px) { .block-container{padding:1.2rem 1rem 3rem} .glass-card{padding:22px} .disc{width:160px;height:160px} }
</style>
""", unsafe_allow_html=True)


def get_season(month):
    if month in (3, 4, 5):
        return "봄"
    if month in (6, 7, 8):
        return "여름"
    if month in (9, 10, 11):
        return "가을"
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
        "digits": birthday.strftime("%Y%m%d"),
    }


def make_waveform(seed):
    points = []
    for x in range(0, 701, 5):
        y = 32 + math.sin((x + seed * 7) * .035) * 10 + math.sin((x + seed * 3) * .071) * 6 + math.sin((x + seed) * .013) * 4
        points.append(f"{x},{y:.2f}")
    return " ".join(points)


def generate_broadcast(client, birthday, info):
    prompt = f"""
너는 음악을 폭넓게 알고 있는 감각적인 라디오 DJ이자 음악 큐레이터다.
사용자의 생년월일 숫자를 창의적인 단서로 해석해, 실제로 발매된 곡 3곡을 직접 선곡하고 개인화된 라디오 방송을 만들어라.

[청취자 정보]
생년월일: {info['birthday']}
생년월일 숫자(YYYYMMDD): {info['digits']}
계절: {info['season']}
숫자 합: {info['digit_sum']}
가상 주파수: {info['frequency']} MHz

[선곡 원칙]
1. 코드에 미리 정해진 후보곡 목록은 없다. 네 음악 지식을 활용해 폭넓은 대중음악 중에서 직접 선택해라.
2. 정확히 3곡을 추천해라. 서로 다른 곡이어야 하며, 실제 발매된 곡으로 널리 알려진 곡을 우선해라.
3. 첫 번째 곡은 태어난 달의 계절감이나 해당 시기의 분위기를 반영해라.
4. 두 번째 곡은 생년월일의 숫자를 제목, 가사로 알려진 소재, 발매 연도, 아티스트의 콘셉트 등과 창의적으로 연결해라. 숫자 연결이 억지스러우면 날짜의 일부만 활용해도 된다.
5. 세 번째 곡은 생년월일 숫자 전체를 하나의 분위기나 이미지로 해석해 어울리는 곡을 골라라.
6. 각 곡마다 왜 이 사람의 생일에 추천하는지 구체적으로 설명해라. 단순히 '분위기가 어울린다'고 반복하지 마라.
7. 곡명과 아티스트명을 지어내지 마라. 실제 존재 여부가 확실하지 않은 곡은 선택하지 말고, 유명하고 정확히 아는 곡을 골라라. 곡의 발매 연도나 가사 등 확실하지 않은 세부 사실은 꾸며내지 마라.
8. 세 곡의 장르나 분위기가 모두 똑같지 않도록 다양성을 줘라.

[방송 문장]
- 모든 문장은 자연스러운 한국어로 작성해라. 곡 제목과 아티스트명은 원어 표기를 유지해도 된다.
- 방송 오프닝은 이전처럼 짧고 자연스럽게, DJ가 청취자에게 편안하게 말을 거는 느낌으로 2~3문장 작성해라. 억지로 길게 늘리거나 생일 축하 문구를 오프닝에 몰아넣지 마라.
- 각 곡의 추천 이유는 2~3문장으로 구체적으로 작성해라.
- 마지막 클로징은 오프닝과 별개의 생일 축하 메시지다. 방송을 마무리하는 상투적인 인사보다, 생일을 맞은 청취자에게 직접 건네는 축하와 응원의 말에 집중해라.
- 클로징은 반드시 정확히 3문장으로 작성해라. 1문장은 생일을 축하하고, 나머지 문장에는 오늘 하루가 기분 좋은 날이 되길 바라는 마음이나 앞으로의 일상을 향한 다정한 응원을 담아라.
- 매번 똑같은 고정 문구나 정형화된 생일 축하 문장을 반복하지 말고, 해당 방송의 제목·선곡 분위기·생일의 계절감을 자연스럽게 반영해 새롭게 작성해라.
- 지나치게 감상적이거나 거창한 약속은 피하고, 친구나 라디오 DJ가 진심으로 건네는 듯 담백하고 따뜻한 말투를 사용해라. 예를 들어 '오늘은 마음껏 축하받아도 좋은 날'처럼 생일에 어울리는 표현이나 '앞으로의 날들도 너답게 채워가길 바란다' 같은 응원은 참고하되, 이 예문을 그대로 복사하지 마라.
- 과장된 운세, 사주, 성격 단정은 하지 마라. 생일 숫자는 창작적인 선곡의 출발점으로만 활용해라.
- 짧은 문구만 나열하지 말고 라디오 방송처럼 자연스럽게 이어지는 문장을 써라.

JSON 형식으로만 답해라. JSON 바깥에 설명을 덧붙이지 마라.
반드시 다음 구조를 지켜라:
{{
  "station_name": "방송국 이름",
  "broadcast_title": "오늘의 방송 제목",
  "tagline": "방송을 대표하는 짧은 문장",
  "opening": "2~3문장의 짧고 자연스러운 한국어 오프닝",
  "tracks": [
    {{"category": "계절에서 찾은 선곡", "title": "실제 곡명", "artist": "아티스트", "reason": "이 곡을 추천한 이유 2~3문장"}},
    {{"category": "숫자에서 찾은 선곡", "title": "실제 곡명", "artist": "아티스트", "reason": "이 곡을 추천한 이유 2~3문장"}},
    {{"category": "생일의 무드 선곡", "title": "실제 곡명", "artist": "아티스트", "reason": "이 곡을 추천한 이유 2~3문장"}}
  ],
  "closing_message": "고정 문구가 아닌, 이 방송의 분위기를 반영해 새롭게 쓴 정확히 3문장의 한국어 생일 축하 및 응원 메시지"
}}
"""
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "너는 한국어 음악 라디오 DJ다. 실제로 존재하는 음악만 추천하고, 요청된 JSON 구조를 정확히 지켜라."},
            {"role": "user", "content": prompt},
        ],
        response_format={"type": "json_object"},
        temperature=0.75,
        max_completion_tokens=8192,
    )
    content = response.choices[0].message.content
    if not content:
        raise ValueError("AI가 빈 응답을 반환했습니다. 다시 시도해 주세요.")
    data = json.loads(content)
    tracks = data.get("tracks", [])
    if len(tracks) != 3:
        raise ValueError("추천곡 3곡을 완성하지 못했습니다. 다시 생성해 주세요.")
    for track in tracks:
        for key in ("title", "artist", "reason", "category"):
            if not track.get(key):
                raise ValueError("추천곡 정보가 일부 누락되었습니다. 다시 생성해 주세요.")
    return data


def get_api_key():
    try:
        return st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        return ""


# ---------- Header and input ----------
st.markdown("""
<div style="display:flex;justify-content:space-between;align-items:center;">
  <div class="eyebrow">PERSONAL MUSIC BROADCAST</div>
  <div class="eyebrow onair"><span class="onair-dot"></span> VOL. 001 · ON AIR</div>
</div>
""", unsafe_allow_html=True)

left, right = st.columns([1.05, .95], gap="large")

with left:
    st.markdown("""
    <div class="glass-card" style="min-height:510px;display:flex;flex-direction:column;justify-content:space-between;">
      <div>
        <div class="eyebrow">A RADIO MADE FOR YOU</div><div style="height:35px"></div>
        <div class="disc"></div>
        <div class="wave-caption">YOUR OWN FREQUENCY</div>
        <div class="wave-bars" aria-label="animated sound wave"><span style="animation-delay:-0ms"></span><span style="animation-delay:-73ms"></span><span style="animation-delay:-146ms"></span><span style="animation-delay:-219ms"></span><span style="animation-delay:-292ms"></span><span style="animation-delay:-365ms"></span><span style="animation-delay:-438ms"></span><span style="animation-delay:-511ms"></span><span style="animation-delay:-584ms"></span><span style="animation-delay:-657ms"></span><span style="animation-delay:-730ms"></span><span style="animation-delay:-803ms"></span><span style="animation-delay:-876ms"></span><span style="animation-delay:-949ms"></span><span style="animation-delay:-1022ms"></span><span style="animation-delay:-1095ms"></span><span style="animation-delay:-1168ms"></span><span style="animation-delay:-1241ms"></span><span style="animation-delay:-1314ms"></span><span style="animation-delay:-1387ms"></span><span style="animation-delay:-1460ms"></span></div>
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
                with st.spinner("당신의 생일에 어울리는 음악을 선곡하고 있어요..."):
                    info = get_birthday_info(birthday)
                    client = Groq(api_key=api_key)
                    broadcast = generate_broadcast(client, birthday, info)
                    st.session_state["birthday_radio_result"] = {
                        "info": info,
                        "broadcast": broadcast,
                    }
        except ValueError as e:
            st.error(str(e) if str(e) else "올바른 날짜인지 확인해 주세요. 예: 20050504")
        except Exception as e:
            st.error(f"방송을 생성하지 못했어요: {e}")


# ---------- Results ----------
if "birthday_radio_result" in st.session_state:
    result = st.session_state["birthday_radio_result"]
    info = result["info"]
    broadcast = result["broadcast"]
    songs = broadcast["tracks"]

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
      <div class="broadcast-title">{html.escape(broadcast.get('broadcast_title','오늘의 생일 방송'))}</div>
      <div style="color:#9997a5;margin-top:12px;font-size:14px;">{html.escape(broadcast.get('tagline','오늘 당신을 위한 작은 음악 방송.'))}</div>
      <hr style="margin:25px 0;border:0;border-top:1px solid rgba(150,145,170,.2);">
      <div class="section-label">DJ 오프닝</div>
      <div class="broadcast-text">{html.escape(broadcast.get('opening',''))}</div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.markdown("""
    <div class="eyebrow">THE SOUNDTRACK OF YOUR DATE</div>
    <div style="font-size:34px;font-weight:800;letter-spacing:-1.5px;margin-top:8px;">오늘의 추천곡 세 곡.</div>
    <div style="font-size:13px;color:#92919d;margin-top:8px;">생일의 계절과 숫자, 그리고 오늘의 분위기에서 출발한 선곡입니다.</div>
    """, unsafe_allow_html=True)

    for index, song in enumerate(songs):
        spotify_url = "https://open.spotify.com/search/" + quote(f"{song['title']} {song['artist']}")
        st.markdown(f"""
        <div class="track-card">
          <div class="track-number">TRACK {index+1:02d} · {html.escape(song['category'])}</div>
          <div style="height:9px"></div>
          <div class="track-title">{html.escape(song['title'])}</div>
          <div class="track-artist">{html.escape(song['artist'])}</div>
          <div class="track-description"><b>이 곡을 추천한 이유</b><br>{html.escape(song['reason'])}</div>
          <div style="margin-top:12px"><a href="{spotify_url}" target="_blank">SPOTIFY에서 곡 찾기 ↗</a></div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.markdown(f"""
    <div class="eyebrow">BEFORE WE SIGN OFF</div>
    <div style="font-size:34px;font-weight:800;letter-spacing:-1.5px;margin-top:8px;">오늘의 마지막 멘트.</div>
    <div class="message-card" style="margin-top:16px;">
      <div class="eyebrow">FINAL BROADCAST · {info['birthday']}</div>
      <div style="height:20px"></div>
      <div class="broadcast-text">{html.escape(broadcast.get('closing_message',''))}</div>
      <div style="height:25px"></div>
      <div style="font-size:12px;color:#9997a5;letter-spacing:1px;">WITH LOVE, YOUR BIRTHDAY RADIO.</div>
    </div>
    """, unsafe_allow_html=True)

    st.caption("추천곡은 AI의 음악 지식을 바탕으로 선곡됩니다. 곡의 실제 발매 정보와 검색 결과는 별도로 확인해 주세요.")
    st.write("")
    if st.button("↻  다른 생일로 다시 듣기"):
        del st.session_state["birthday_radio_result"]
        st.rerun()

    st.markdown('<div style="text-align:center;margin-top:45px;color:#aaa8b5;font-size:10px;letter-spacing:2px;">BIRTHDAY RADIO · END OF TRANSMISSION</div>', unsafe_allow_html=True)
