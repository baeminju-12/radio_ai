import streamlit as st
import streamlit.components.v1 as components
from groq import Groq
from datetime import date, datetime
import math
import html
import json
from urllib.parse import quote
from urllib.request import Request, urlopen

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
:root { --ink:#171717; --muted:#858585; --line:#e7e7e7; --paper:#ffffff; }
html, body, [class*="css"] { font-family:Helvetica, Arial, 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif !important; color:var(--ink); }
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stAppViewContainer"] > .main,
[data-testid="stHeader"] {
  background:#ffffff !important;
  color:#171717 !important;
}
header[data-testid="stHeader"] { background:transparent; }
#MainMenu, footer { visibility:hidden; }
.block-container { max-width:1240px; padding-top:2.2rem; padding-bottom:5rem; }
.brand { text-align:center; font-size:19px; font-weight:700; letter-spacing:1.5px; line-height:1.1; }
.brand-sub { text-align:center; font-family:Helvetica,Arial,sans-serif; color:#777; font-size:11px; letter-spacing:2px; margin-top:4px; }
.topline { display:flex; justify-content:space-between; align-items:center; padding:0 0 15px; border-bottom:1px solid var(--line); font-size:12px; letter-spacing:1px; color:#555; }
.hero-panel { background:#ffffff; border:1px solid #e8e8e8; min-height:440px; padding:24px 30px; }
.eyebrow { font-family:Helvetica,Arial,sans-serif; font-size:12px; letter-spacing:1.5px; color:#777; text-transform:uppercase; }
.hero-title { font-size:clamp(44px,6vw,78px); font-weight:500; line-height:.88; letter-spacing:-5px; margin:18px 0 10px; color:#111; }
.hero-subtitle { color:#777; font-size:16px; line-height:1.8; }
.section-label { font-family:Helvetica,Arial,sans-serif; font-size:12px; letter-spacing:1.5px; color:#888; margin-bottom:12px; }
.frequency { font-size:clamp(42px,6vw,68px); font-weight:500; letter-spacing:-4px; line-height:1; color:#171717; }
.frequency-unit { font-family:Helvetica,Arial,sans-serif; font-size:16px; color:#888; letter-spacing:0; }
.broadcast-title { font-size:clamp(30px,4vw,48px); font-weight:600; letter-spacing:-2px; line-height:1.1; }
.broadcast-text { color:#555; font-size:17px; line-height:1.95; white-space:pre-wrap; }
.result-panel { background:#ffffff; border:1px solid #e8e8e8; padding:28px 32px; }
.track-tile { background:#fff; border:1px solid #e4e4e0; padding:12px; height:100%; }
.track-number { font-family:Helvetica,Arial,sans-serif; font-size:12px; color:#888; letter-spacing:1px; }
.track-title { font-size:18px; font-weight:700; color:#171717; line-height:1.35; margin-top:8px; }
.track-artist { font-size:14px; color:#888; margin-top:4px; }
.track-category { font-family:Helvetica,Arial,sans-serif; font-size:11px; color:#999; margin-top:12px; letter-spacing:.8px; }
.message-card { background:#ffffff; border:1px solid #e8e8e8; padding:28px 32px; }
.disc-wrap { width:100%; display:flex; justify-content:center; align-items:center; padding:10px 0 18px; overflow:hidden; }
.disc {
  width:min(330px,27vw);
  height:min(330px,27vw);
  min-width:220px;
  min-height:220px;
  flex:0 0 auto;
  border-radius:50%;
  position:relative;
  display:flex;
  align-items:center;
  justify-content:center;
  overflow:hidden;
  isolation:isolate;
  background:
    radial-gradient(circle at 50% 50%, transparent 0 12%, rgba(255,255,255,.10) 12.2%, transparent 12.8% 18%, rgba(255,255,255,.07) 18.2%, transparent 18.8% 26%, rgba(255,255,255,.08) 26.2%, transparent 26.8% 34%, rgba(255,255,255,.07) 34.2%, transparent 34.8% 42%, rgba(255,255,255,.08) 42.2%, transparent 42.8% 50%, rgba(255,255,255,.08) 50.2%, transparent 50.8% 58%, rgba(255,255,255,.07) 58.2%, transparent 58.8% 66%, rgba(255,255,255,.08) 66.2%, transparent 66.8% 74%, rgba(255,255,255,.07) 74.2%, transparent 74.8%),
    repeating-radial-gradient(circle at 50% 50%, #171717 0px, #252525 1px, #090909 2px, #303030 3px, #111 4px, #191919 5px);
  border:1px solid #222;
  box-shadow:0 16px 34px rgba(0,0,0,.18), inset 0 0 22px rgba(0,0,0,.85);
  animation:vinyl-spin 9s linear infinite;
  will-change:transform;
  transform:translateZ(0);
}
.disc:before {
  content:"";
  position:absolute;
  inset:0;
  border-radius:50%;
  z-index:1;
  pointer-events:none;
  background:
    conic-gradient(from 215deg at 50% 50%,
      transparent 0deg,
      rgba(255,255,255,.02) 28deg,
      rgba(255,255,255,.27) 58deg,
      rgba(255,255,255,.035) 88deg,
      transparent 132deg,
      rgba(255,255,255,.13) 190deg,
      transparent 235deg,
      rgba(255,255,255,.025) 300deg,
      transparent 360deg);
  mix-blend-mode:screen;
}
.disc:after {
  content:"";
  position:absolute;
  width:78px;
  height:78px;
  border-radius:50%;
  z-index:2;
  background:
    radial-gradient(circle at 50% 50%, #222 0 3px, transparent 3.5px),
    radial-gradient(circle at 34% 28%, #fff 0, #f5f5f2 42%, #d8d8d5 100%);
  border:1px solid #bdbdb8;
  box-shadow:0 0 0 5px rgba(0,0,0,.10), inset 0 1px 3px rgba(0,0,0,.12);
}
@keyframes vinyl-spin {
  from { transform:rotate(0deg) translateZ(0); }
  to { transform:rotate(360deg) translateZ(0); }
}

.wave-caption { text-align:center; color:#888; font-family:Helvetica,Arial,sans-serif; font-size:11px; letter-spacing:1.5px; margin-top:3px; }
.wave-bars { height:22px; display:flex; align-items:center; justify-content:center; gap:3px; margin:8px auto 0; }
.wave-bars span { display:block; width:2px; height:6px; background:#777; transform-origin:center; animation:wave 850ms ease-in-out infinite alternate; }
.wave-bars span:nth-child(3n) { animation-duration:620ms; }
.wave-bars span:nth-child(4n) { animation-delay:-420ms; }
@keyframes wave { from { transform:scaleY(.5); opacity:.45; } to { transform:scaleY(2.3); opacity:1; } }
.onair { display:inline-flex; align-items:center; gap:7px; }
.onair-dot { width:6px; height:6px; border-radius:50%; background:#a34b4b; }
div[data-testid="stTextInput"] input { background:#fff; border:1px solid #e8e8e8; border-radius:0; padding:14px 15px; color:#171717; font-size:16px; }
div[data-testid="stTextInput"] input:focus { border-color:#bdbdbd; box-shadow:none; }
.stButton>button, .stFormSubmitButton>button { width:100%; border:1px solid #171717; border-radius:0; min-height:46px; background:#171717; color:white; font-size:11px; font-weight:600; letter-spacing:1px; transition:all .2s ease; }
.stButton>button:hover, .stFormSubmitButton>button:hover { border-color:#555; background:#444; color:white; transform:translateY(-1px); }
div[data-testid="stForm"] { border:0; padding:0; }
hr { border-color:#dededb; }
a { color:#555 !important; text-decoration:underline !important; font-size:10px; }
@media(max-width:700px) { .block-container{padding:1rem .8rem 3rem} .hero-panel{padding:20px} .disc{width:220px;height:220px;min-width:220px;min-height:220px} .hero-title{letter-spacing:-3px} }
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


@st.cache_data(ttl=86400, show_spinner=False)
def get_album_art(title, artist):
    """Fetch the matching album artwork from Apple's public iTunes Search API."""
    query = quote(f"{title} {artist}")
    url = f"https://itunes.apple.com/search?term={query}&entity=song&limit=8"
    try:
        request = Request(url, headers={"User-Agent": "BirthdayRadio/1.0"})
        with urlopen(request, timeout=6) as response:
            payload = json.loads(response.read().decode("utf-8"))
        results = payload.get("results", [])
        wanted_title = title.casefold().strip()
        wanted_artist = artist.casefold().strip()
        # Prefer close title + artist matches; otherwise use the first search result.
        for item in results:
            returned_title = item.get("trackName", "").casefold()
            returned_artist = item.get("artistName", "").casefold()
            title_match = wanted_title in returned_title or returned_title in wanted_title
            artist_match = wanted_artist in returned_artist or returned_artist in wanted_artist
            if title_match and artist_match and item.get("artworkUrl100"):
                return item["artworkUrl100"].replace("100x100bb", "600x600bb")
        if results and results[0].get("artworkUrl100"):
            return results[0]["artworkUrl100"].replace("100x100bb", "600x600bb")
    except Exception:
        pass
    return None


def get_api_key():
    try:
        return st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        return ""


# ---------- Header and input ----------
st.markdown("""
<div class="brand">BIRTHDAY RADIO</div>
<div class="brand-sub">PERSONAL MUSIC BROADCAST</div>
<div style="height:42px"></div>
<div class="topline"><span>B/R</span><span>ARTISTS　　MIXTAPE　　ON AIR</span></div>
""", unsafe_allow_html=True)

left, right = st.columns([1.08, .92], gap="large")

with left:
    st.markdown("""
    <div class="hero-panel" style="height:100%;min-height:440px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;">
      <div class="eyebrow">A RADIO MADE FOR YOU</div>
      <div>
        <div class="disc-wrap"><div class="disc" aria-label="Spinning vinyl record"></div></div>
        <div class="wave-caption">YOUR OWN FREQUENCY ·  FM</div>
        <div class="wave-bars"><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span></div>
      </div>
      <div style="display:flex;justify-content:space-between;align-items:end;gap:15px;">
        <div><div class="hero-title">BIRTHDAY<br>RADIO.</div><div class="hero-subtitle">Every date has its own frequency.<br>Tune in to the day you were born.</div></div>
        <div class="eyebrow" style="white-space:nowrap;padding-bottom:5px;">EST. FOR YOU</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

with right:
    st.markdown("""
    <div class="hero-panel" style="min-height:440px;">
      <div class="eyebrow">START YOUR BROADCAST</div>
      <div style="height:45px"></div>
      <div style="font-size:clamp(34px,4vw,52px);font-weight:500;letter-spacing:-2.5px;line-height:.98;">When were<br>you born?</div>
      <div style="color:#777;font-size:16px;margin-top:18px;line-height:1.8;">생년월일을 입력하면 당신만을 위한<br>세 곡의 사운드트랙을 선곡합니다.</div>
      <div style="height:35px"></div>
    """, unsafe_allow_html=True)

    api_key = get_api_key()
    if not api_key:
        api_key = st.text_input("GROQ API KEY", type="password", placeholder="gsk_...")

    with st.form("birthday_form"):
        birthday_input = st.text_input("DATE OF BIRTH", placeholder="YYYYMMDD  ·  예: 20050504", max_chars=8)
        submitted = st.form_submit_button("TUNE IN  →")

    st.caption("1970.01.01 — TODAY · 숫자 8자리로 입력해 주세요.")
    st.markdown("</div>", unsafe_allow_html=True)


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
                    st.session_state["selected_track"] = 0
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
    <div style="font-size:clamp(38px,5vw,58px);font-weight:700;letter-spacing:-2px;margin-top:10px;">THE THREE TRACKS.</div>
    <div style="font-size:13px;color:#92919d;margin-top:8px;">생일의 계절과 숫자에서 출발한 세 가지 선곡.</div>
    """, unsafe_allow_html=True)

    # Drag-to-scroll vinyl carousel. Nothing is selected until the user clicks a record.
    carousel_items = []
    for index, song in enumerate(songs):
        art_url = get_album_art(song["title"], song["artist"])
        carousel_items.append({
            "index": index + 1,
            "title": song["title"],
            "artist": song["artist"],
            "category": song["category"],
            "reason": song["reason"],
            "art": art_url,
        })

    carousel_data = json.dumps(carousel_items, ensure_ascii=False).replace("</", "<\\/")
    carousel_html = r"""
    <div id="br-carousel-root">
      <div class="br-carousel-top">
        <div class="br-carousel-hint">앨범을 잡고 좌우로 밀어보세요</div>
        <div class="br-carousel-count" id="br-count">01 — 03</div>
      </div>
      <div class="br-viewport" id="br-viewport">
        <div class="br-track" id="br-track"></div>
      </div>
      <div class="br-carousel-bottom">
        <div class="br-progress"><span id="br-progress"></span></div>
        <div class="br-arrows">
          <button type="button" id="br-prev" aria-label="이전 곡">←</button>
          <button type="button" id="br-next" aria-label="다음 곡">→</button>
        </div>
      </div>
      <section class="br-detail" id="br-detail" aria-live="polite">
        <div class="br-detail-placeholder">
          <span class="br-detail-kicker">SELECT A RECORD</span>
          <p>앨범을 선택하면<br>이곳에 곡의 이야기가 펼쳐집니다.</p>
        </div>
      </section>
    </div>
    <style>
      #br-carousel-root {
        --ink:#111; --muted:#777; --line:#e8e8e8;
        color:var(--ink); font-family:Helvetica,Arial,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;
        width:100%; box-sizing:border-box;
      }
      #br-carousel-root * { box-sizing:border-box; }
      .br-carousel-top { display:flex; justify-content:space-between; align-items:center; margin:0 0 15px; }
      .br-carousel-hint { font-size:14px; color:#777; }
      .br-carousel-count { font-size:12px; letter-spacing:1.5px; color:#888; }
      .br-viewport {
        width:100%; overflow-x:auto; overflow-y:hidden; cursor:grab;
        scrollbar-width:none; -ms-overflow-style:none;
        scroll-snap-type:x mandatory; scroll-behavior:smooth;
        padding:2px 0 12px; touch-action:pan-y;
      }
      .br-viewport::-webkit-scrollbar { display:none; }
      .br-viewport.br-dragging { cursor:grabbing; scroll-behavior:auto; scroll-snap-type:none; }
      .br-track { display:flex; gap:24px; width:max-content; padding:0 2px; }
      .br-card {
        flex:0 0 clamp(250px, 34vw, 430px); width:clamp(250px, 34vw, 430px);
        scroll-snap-align:start; border:0; padding:0; background:transparent;
        text-align:left; color:var(--ink); cursor:pointer; outline:none;
        transition:transform .35s ease, opacity .35s ease;
      }
      .br-card:hover { transform:translateY(-5px); }
      .br-card:focus-visible .br-cover { outline:2px solid #111; outline-offset:4px; }
      .br-cover {
        width:100%; aspect-ratio:1/1; background:#f2f2f2; overflow:hidden;
        position:relative; border-radius:2px; box-shadow:0 3px 10px rgba(0,0,0,.06);
      }
      .br-cover img { display:block; width:100%; height:100%; object-fit:cover; pointer-events:none; user-select:none; }
      .br-cover-fallback {
        width:100%; height:100%; display:flex; align-items:center; justify-content:center;
        background:linear-gradient(135deg,#f4f4f4,#dedede); color:#888;
        font-size:13px; letter-spacing:2px;
      }
      .br-card-meta { padding:18px 2px 4px; }
      .br-card-index { font-size:12px; color:#999; letter-spacing:1.8px; margin-bottom:11px; }
      .br-card-title { font-size:clamp(19px,2vw,25px); line-height:1.15; font-weight:700; letter-spacing:-.5px; }
      .br-card-artist { font-size:16px; color:#777; margin-top:8px; }
      .br-card-category { font-size:13px; color:#aaa; margin-top:14px; }
      .br-card.is-selected .br-cover { box-shadow:0 0 0 2px #111, 0 12px 26px rgba(0,0,0,.12); }
      .br-carousel-bottom { display:flex; align-items:center; justify-content:space-between; margin:12px 0 28px; }
      .br-progress { height:2px; background:#e9e9e9; flex:1; margin-right:22px; overflow:hidden; }
      .br-progress span { display:block; height:100%; width:0%; background:#111; transition:width .25s ease; }
      .br-arrows { display:flex; gap:8px; }
      .br-arrows button {
        width:42px; height:42px; border:1px solid #dcdcdc; background:#fff;
        color:#111; font-size:22px; cursor:pointer; border-radius:50%;
        transition:background .2s,color .2s,border .2s;
      }
      .br-arrows button:hover { background:#111; color:#fff; border-color:#111; }
      .br-detail { max-height:0; opacity:0; overflow:hidden; transform:translateY(18px);
        border:0 solid #e8e8e8; transition:max-height .55s cubic-bezier(.2,.75,.2,1), opacity .35s ease, transform .45s ease, padding .45s ease, border-width .3s ease;
        padding:0 30px; background:#fff; }
      .br-detail.open { max-height:650px; opacity:1; transform:translateY(0); padding:30px; border-width:1px; }
      .br-detail-inner { display:grid; grid-template-columns:minmax(150px, .32fr) 1fr; gap:32px; align-items:start; }
      .br-detail-art { width:100%; aspect-ratio:1/1; object-fit:cover; }
      .br-detail-kicker { display:block; font-size:12px; letter-spacing:2px; color:#999; margin-bottom:18px; }
      .br-detail-title { font-size:clamp(30px,4vw,48px); font-weight:700; letter-spacing:-1.5px; line-height:1.08; }
      .br-detail-artist { font-size:17px; color:#777; margin-top:10px; }
      .br-detail-rule { border:0; border-top:1px solid #e5e5e5; margin:24px 0; }
      .br-detail-label { font-size:12px; letter-spacing:1.5px; color:#999; margin-bottom:10px; }
      .br-detail-reason { font-size:17px; line-height:1.85; color:#444; white-space:pre-wrap; }
      .br-detail-link { display:inline-block; margin-top:20px; font-size:13px; color:#555; text-decoration:underline; }
      .br-detail-placeholder { padding:36px 0; text-align:center; color:#888; }
      .br-detail-placeholder p { font-size:20px; line-height:1.6; color:#777; margin:0; }
      @media(max-width:700px) {
        .br-card { flex-basis:78vw; width:78vw; }
        .br-track { gap:16px; }
        .br-detail.open { padding:20px; }
        .br-detail-inner { grid-template-columns:1fr; gap:20px; }
        .br-detail-art { max-width:220px; }
        .br-card-title { font-size:21px; }
      }
    </style>
    <script>
    (() => {
      const items = __CAROUSEL_DATA__;
      const root = document.getElementById("br-carousel-root");
      if (!root || root.dataset.ready === "1") return;
      root.dataset.ready = "1";
      const viewport = root.querySelector("#br-viewport");
      const track = root.querySelector("#br-track");
      const detail = root.querySelector("#br-detail");
      const count = root.querySelector("#br-count");
      const progress = root.querySelector("#br-progress");
      let selected = -1, pointerDown = false, startX = 0, startScroll = 0, dragged = false;

      const esc = (v) => String(v ?? "").replace(/[&<>"']/g, c => ({
        "&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"
      }[c]));

      track.innerHTML = items.map((item, i) => `
        <button type="button" class="br-card" data-index="${i}" aria-label="${esc(item.title)} 상세 보기">
          <div class="br-cover">
            ${item.art ? `<img src="${esc(item.art)}" alt="${esc(item.title)} 앨범 커버" draggable="false">`
              : `<div class="br-cover-fallback">BIRTHDAY RADIO</div>`}
          </div>
          <div class="br-card-meta">
            <div class="br-card-index">TRACK ${String(i+1).padStart(2,"0")}</div>
            <div class="br-card-title">${esc(item.title)}</div>
            <div class="br-card-artist">${esc(item.artist)}</div>
            <div class="br-card-category">${esc(item.category)}</div>
          </div>
        </button>`).join("");

      function updatePosition() {
        const max = Math.max(1, viewport.scrollWidth - viewport.clientWidth);
        const ratio = viewport.scrollLeft / max;
        progress.style.width = `${Math.max(0, Math.min(1, ratio)) * 100}%`;
        const active = Math.min(items.length, Math.max(1, Math.round(ratio * (items.length-1)) + 1));
        count.textContent = `${String(active).padStart(2,"0")} — ${String(items.length).padStart(2,"0")}`;
      }
      function selectCard(i) {
        selected = i;
        root.querySelectorAll(".br-card").forEach((card, n) => {
          card.classList.toggle("is-selected", n === i);
          card.setAttribute("aria-pressed", n === i ? "true" : "false");
        });
        const item = items[i];
        const listen = "https://open.spotify.com/search/" + encodeURIComponent(item.title + " " + item.artist);
        detail.innerHTML = `
          <div class="br-detail-inner">
            <div>${item.art ? `<img class="br-detail-art" src="${esc(item.art)}" alt="">` : `<div class="br-cover-fallback">BIRTHDAY RADIO</div>`}</div>
            <div>
              <span class="br-detail-kicker">TRACK ${String(i+1).padStart(2,"0")} · ${esc(item.category)}</span>
              <div class="br-detail-title">${esc(item.title)}</div>
              <div class="br-detail-artist">${esc(item.artist)}</div>
              <hr class="br-detail-rule">
              <div class="br-detail-label">WHY THIS SONG</div>
              <div class="br-detail-reason">${esc(item.reason)}</div>
              <a class="br-detail-link" href="${listen}" target="_blank" rel="noopener">LISTEN / SEARCH ↗</a>
            </div>
          </div>`;
        detail.classList.add("open");
        count.textContent = `${String(i+1).padStart(2,"0")} — ${String(items.length).padStart(2,"0")}`;
        const card = track.querySelector(`[data-index="${i}"]`);
        if (card) card.scrollIntoView({behavior:"smooth",block:"nearest",inline:"center"});
      }

      track.addEventListener("click", (event) => {
        const card = event.target.closest(".br-card");
        if (!card || dragged) return;
        selectCard(Number(card.dataset.index));
      });

      viewport.addEventListener("pointerdown", (event) => {
        if (event.pointerType === "mouse" && event.button !== 0) return;
        pointerDown = true; dragged = false; startX = event.clientX; startScroll = viewport.scrollLeft;
        viewport.classList.add("br-dragging");
        if (event.pointerType === "mouse") viewport.setPointerCapture(event.pointerId);
      });
      viewport.addEventListener("pointermove", (event) => {
        if (!pointerDown) return;
        const delta = event.clientX - startX;
        if (Math.abs(delta) > 5) dragged = true;
        if (dragged) viewport.scrollLeft = startScroll - delta;
      });
      const stopDrag = () => {
        if (!pointerDown) return;
        pointerDown = false;
        viewport.classList.remove("br-dragging");
        if (dragged) setTimeout(() => { dragged = false; }, 80);
      };
      viewport.addEventListener("pointerup", stopDrag);
      viewport.addEventListener("pointercancel", stopDrag);
      viewport.addEventListener("lostpointercapture", stopDrag);
      viewport.addEventListener("scroll", updatePosition, {passive:true});
      root.querySelector("#br-prev").addEventListener("click", () => {
        viewport.scrollBy({left:-viewport.clientWidth*.72,behavior:"smooth"});
      });
      root.querySelector("#br-next").addEventListener("click", () => {
        viewport.scrollBy({left:viewport.clientWidth*.72,behavior:"smooth"});
      });
      updatePosition();
    })();
    </script>
    """
    carousel_html = carousel_html.replace("__CAROUSEL_DATA__", carousel_data)
    components.html(carousel_html, height=940, scrolling=False)

    st.write("")
    st.markdown(f"""
    <div class="eyebrow">BEFORE WE SIGN OFF</div>
    <div style="font-size:clamp(38px,5vw,58px);font-weight:700;letter-spacing:-2px;margin-top:10px;">A NOTE FOR YOUR BIRTHDAY.</div>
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
