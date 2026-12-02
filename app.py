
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
