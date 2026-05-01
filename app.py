import streamlit as st
import streamlit.components.v1 as components
from dotenv import load_dotenv
load_dotenv()

st.set_page_config(
    page_title="ResearchMind — AI Research System",
    page_icon="🔬",
    layout="wide"
)

# ── Base page styles (safe — these go into the main Streamlit frame) ───────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Barlow:wght@300;400;500;600&family=Barlow+Condensed:wght@400;600;700&display=swap');

*, *::before, *::after { box-sizing: border-box; }
html, body, [data-testid="stAppViewContainer"] {
    background: #0a0a0a !important;
    color: #e8e0d5 !important;
    font-family: 'Barlow', sans-serif !important;
}
[data-testid="stHeader"] { background: transparent !important; }
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 0 !important; max-width: 100% !important; }

.hero {
    text-align: center; padding: 80px 40px 56px;
    border-bottom: 1px solid #181818;
    position: relative; overflow: hidden;
}
.hero::before {
    content:''; position:absolute; top:-150px; left:50%;
    transform:translateX(-50%); width:700px; height:400px;
    background:radial-gradient(ellipse,rgba(255,90,0,0.07) 0%,transparent 70%);
    pointer-events:none;
}
.hero-label {
    font-family:'Barlow Condensed',sans-serif; font-size:12px; font-weight:600;
    letter-spacing:7px; color:#ff5a00; text-transform:uppercase; margin-bottom:22px;
}
.hero-title {
    font-family:'Bebas Neue',sans-serif; font-size:clamp(64px,9vw,130px);
    line-height:0.9; color:#e8e0d5; margin-bottom:26px;
}
.hero-title span { color:#ff5a00; }
.hero-subtitle {
    font-size:16px; font-weight:300; color:#6a6460;
    max-width:500px; margin:0 auto; line-height:1.7;
}
.input-label {
    font-family:'Barlow Condensed',sans-serif; font-size:11px; font-weight:600;
    letter-spacing:5px; color:#ff5a00; text-transform:uppercase; margin-bottom:10px;
}
[data-testid="stTextInput"] input {
    background:#111111 !important; border:1px solid #222 !important;
    border-radius:6px !important; color:#e8e0d5 !important;
    font-family:'Barlow',sans-serif !important;
    font-size:16px !important; padding:18px 20px !important;
}
[data-testid="stTextInput"] input:focus {
    border-color:#ff5a00 !important;
    box-shadow:0 0 0 2px rgba(255,90,0,0.10) !important;
}
[data-testid="stTextInput"] label { display:none !important; }
[data-testid="stButton"] > button {
    background:#ff5a00 !important; color:#0a0a0a !important;
    border:none !important; border-radius:6px !important;
    font-family:'Barlow Condensed',sans-serif !important;
    font-size:17px !important; font-weight:700 !important;
    letter-spacing:2px !important; padding:16px 32px !important;
    width:100% !important; text-transform:uppercase !important;
}
[data-testid="stButton"] > button:hover { background:#ff7530 !important; }
.try-row { margin-top:28px; }
.try-label {
    font-family:'Barlow Condensed',sans-serif; font-size:11px; letter-spacing:4px;
    color:#333; text-transform:uppercase; margin-bottom:12px;
}
.chips { display:flex; gap:10px; flex-wrap:wrap; }
.chip {
    background:#111; border:1px solid #1e1e1e; border-radius:20px;
    padding:6px 16px; font-size:13px; color:#4a4a4a; font-family:'Barlow',sans-serif;
}
.content-pad { padding: 44px 52px 60px; margin-right: 400px; }
.section-label {
    font-family:'Barlow Condensed',sans-serif; font-size:11px; font-weight:600;
    letter-spacing:5px; color:#ff5a00; text-transform:uppercase;
    margin-bottom:14px; margin-top:36px;
}
.report-card {
    background:#0d0d0d; border:1px solid #ff5a00;
    border-radius:8px; padding:30px 34px;
}
.feedback-card {
    background:#0d0d0d; border:1px solid #233423;
    border-radius:8px; padding:26px 30px;
}
[data-testid="stExpander"] {
    background:#0d0d0d !important; border:1px solid #1a1a1a !important;
    border-radius:8px !important;
}
[data-testid="stDownloadButton"] > button {
    background:transparent !important; border:1px solid #222 !important;
    color:#5a5a5a !important; font-family:'Barlow Condensed',sans-serif !important;
    font-size:13px !important; letter-spacing:2px !important;
    text-transform:uppercase !important; padding:12px 28px !important;
    border-radius:6px !important;
}
[data-testid="stDownloadButton"] > button:hover {
    border-color:#ff5a00 !important; color:#ff5a00 !important;
}
hr { border-color:#181818 !important; margin:28px 0 !important; }
</style>
""", unsafe_allow_html=True)


# ── Sidebar injected into window.parent via components.html ───────────────────
# This is the KEY fix: components.html() runs in its own iframe,
# but window.parent gives us access to the real Streamlit page DOM.

def inject_sidebar(statuses):
    """
    Injects (or updates) the sidebar in the PARENT Streamlit page.
    Called once at start (statuses=[0,0,0,0]) and after each step.
    """
    steps_data = str(statuses)  # e.g. [1,0,0,0]
    components.html(f"""
    <script>
    (function() {{
        const doc = window.parent.document;

        // ── Inject styles into parent once ──────────────────────────────────
        if (!doc.getElementById('rm-styles')) {{
            const style = doc.createElement('style');
            style.id = 'rm-styles';
            style.textContent = `
                @import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Barlow:wght@300;400;600&family=Barlow+Condensed:wght@400;600;700&display=swap');

                #rm-sidebar {{
                    position: fixed; top: 0; right: 0;
                    width: 380px; height: 100vh;
                    background: #0d0d0d;
                    border-left: 1px solid #1e1e1e;
                    padding: 48px 28px;
                    overflow-y: auto; z-index: 9999;
                    transition: transform 0.35s cubic-bezier(0.4,0,0.2,1);
                    font-family: 'Barlow', sans-serif;
                }}
                #rm-sidebar.rm-hidden {{ transform: translateX(100%); }}

                #rm-toggle {{
                    position: fixed; top: 50%; right: 380px;
                    transform: translateY(-50%);
                    z-index: 10000;
                    transition: right 0.35s cubic-bezier(0.4,0,0.2,1);
                }}
                #rm-toggle.rm-hidden {{ right: 0; }}

                #rm-toggle-btn {{
                    background: #ff5a00; border: none;
                    border-radius: 6px 0 0 6px;
                    padding: 14px 10px; cursor: pointer;
                    display: flex; flex-direction: column;
                    align-items: center; gap: 6px;
                    box-shadow: -3px 0 16px rgba(0,0,0,0.6);
                }}
                #rm-toggle-btn:hover {{ background: #ff7530; }}
                #rm-toggle-arrow {{
                    font-size: 15px; color: #0a0a0a;
                    font-weight: 900; font-family: monospace;
                }}
                #rm-toggle-lbl {{
                    font-family: 'Barlow Condensed', sans-serif;
                    font-size: 9px; font-weight: 700;
                    letter-spacing: 2px; color: #0a0a0a;
                    text-transform: uppercase;
                    writing-mode: vertical-rl;
                }}
                .rm-pipeline-title {{
                    font-family: 'Barlow Condensed', sans-serif;
                    font-size: 20px; font-weight: 700;
                    letter-spacing: 3px; color: #e8e0d5;
                    text-transform: uppercase; margin-bottom: 24px;
                }}
                .rm-step {{
                    background: #111; border: 1px solid #1a1a1a;
                    border-radius: 8px; padding: 18px 20px; margin-bottom: 10px;
                    display: flex; align-items: flex-start; gap: 14px;
                    transition: border-color 0.3s;
                }}
                .rm-step.active {{ border-color: #ff5a00; }}
                .rm-step.done   {{ border-color: #2a4a2a; }}
                .rm-step-num {{
                    font-family: 'Barlow Condensed', sans-serif;
                    font-size: 11px; font-weight: 600; letter-spacing: 2px;
                    color: #2e2e2e; min-width: 22px; padding-top: 2px;
                }}
                .rm-step-num.active {{ color: #ff5a00; }}
                .rm-step-num.done   {{ color: #4a8a4a; }}
                .rm-step-name {{
                    font-family: 'Barlow Condensed', sans-serif;
                    font-size: 16px; font-weight: 700;
                    color: #e8e0d5; margin-bottom: 3px;
                }}
                .rm-step-desc {{ font-size: 12px; color: #3e3e3e; font-weight: 300; }}
                .rm-badge {{
                    font-family: 'Barlow Condensed', sans-serif;
                    font-size: 10px; font-weight: 600; letter-spacing: 2px;
                    padding: 3px 10px; border-radius: 20px;
                    text-transform: uppercase; white-space: nowrap;
                }}
                .rm-badge.done   {{ background: #162416; color: #4a8a4a; }}
                .rm-badge.active {{ background: #2a1200; color: #ff5a00; }}
                .rm-badge.idle   {{ background: #161616; color: #2e2e2e; }}
            `;
            doc.head.appendChild(style);
        }}

        // ── Create sidebar if not exists ─────────────────────────────────────
        if (!doc.getElementById('rm-sidebar')) {{
            // Sidebar
            const sidebar = doc.createElement('div');
            sidebar.id = 'rm-sidebar';
            sidebar.innerHTML = '<div class="rm-pipeline-title">Pipeline</div><div id="rm-steps"></div>';
            doc.body.appendChild(sidebar);

            // Toggle button
            const toggle = doc.createElement('div');
            toggle.id = 'rm-toggle';
            toggle.innerHTML = `
                <button id="rm-toggle-btn" onclick="
                    var s = window.document.getElementById('rm-sidebar');
                    var t = window.document.getElementById('rm-toggle');
                    var hidden = s.classList.toggle('rm-hidden');
                    t.classList.toggle('rm-hidden', hidden);
                    window.document.getElementById('rm-toggle-arrow').textContent = hidden ? '«' : '»';
                    window.document.getElementById('rm-toggle-lbl').textContent   = hidden ? 'Show' : 'Hide';
                ">
                    <span id="rm-toggle-arrow">»</span>
                    <span id="rm-toggle-lbl">Hide</span>
                </button>`;
            doc.body.appendChild(toggle);
        }}

        // ── Render / update steps ────────────────────────────────────────────
        const STEPS = [
            ['Search Agent',  'Gathers recent web information'],
            ['Reader Agent',  'Scrapes & extracts deep content'],
            ['Writer',        'Drafts the research report'],
            ['Critic',        'Reviews & scores the report'],
        ];
        const statuses = {steps_data};
        const container = doc.getElementById('rm-steps');
        if (container) {{
            container.innerHTML = statuses.map((s, i) => {{
                const cls   = s===2 ? 'done' : s===1 ? 'active' : '';
                const badge = s===2
                    ? '<span class="rm-badge done">✓ Done</span>'
                    : s===1
                    ? '<span class="rm-badge active">Running</span>'
                    : '<span class="rm-badge idle">Waiting</span>';
                return `
                <div class="rm-step ${{cls}}">
                    <div class="rm-step-num ${{cls}}">0${{i+1}}</div>
                    <div style="flex:1">
                        <div class="rm-step-name">${{STEPS[i][0]}}</div>
                        <div class="rm-step-desc">${{STEPS[i][1]}}</div>
                    </div>
                    ${{badge}}
                </div>`;
            }}).join('');
        }}
    }})();
    </script>
    """, height=0, scrolling=False)


# ── Render sidebar initially (all idle) ───────────────────────────────────────
inject_sidebar([0, 0, 0, 0])

# ── Hero ───────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-label">Multi-Agent AI System</div>
    <div class="hero-title">Research<span>Mind</span></div>
    <div class="hero-subtitle">
        Four specialized AI agents collaborate — searching, scraping,
        writing, and critiquing — to deliver a polished research report on any topic.
    </div>
</div>
""", unsafe_allow_html=True)

# ── Content ────────────────────────────────────────────────────────────────────
st.markdown('<div class="content-pad">', unsafe_allow_html=True)

st.markdown('<div class="input-label">Research Topic</div>', unsafe_allow_html=True)
topic = st.text_input("topic", placeholder="e.g. Quantum computing breakthroughs in 2025",
                      label_visibility="collapsed")
run_btn = st.button("⚡  Run Research Pipeline")

st.markdown("""
<div class="try-row">
    <div class="try-label">Try →</div>
    <div class="chips">
        <span class="chip">LLM agents 2025</span>
        <span class="chip">Quantum computing</span>
        <span class="chip">Climate tech</span>
        <span class="chip">GPT-5 capabilities</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Pipeline run ───────────────────────────────────────────────────────────────
if run_btn:
    if not topic.strip():
        st.warning("⚠️  Please enter a research topic.")
        st.stop()

    from agent import build_search_agent, build_reader_agent, writer_chain, critic_chain
    state = {}

    # Step 1
    inject_sidebar([1,0,0,0])
    with st.status("🔍  Search Agent — gathering information...", expanded=True) as s1:
        try:
            res = build_search_agent().invoke({"messages":[("user",
                      f"Find recent and reliable information about: {topic}")]})
            raw = res["messages"][-1].content
            state['search_results'] = raw[0]['text'] if isinstance(raw,list) else raw
            inject_sidebar([2,0,0,0])
            s1.update(label="✅  Search Agent — complete", state="complete")
        except Exception as e:
            inject_sidebar([0,0,0,0])
            s1.update(label="❌  Search Agent — failed", state="error")
            st.error(str(e)); st.stop()

    with st.expander("📄  Search Results", expanded=False):
        st.markdown(state['search_results'])

    # Step 2
    inject_sidebar([2,1,0,0])
    with st.status("🌐  Reader Agent — scraping resources...", expanded=True) as s2:
        try:
            res = build_reader_agent().invoke({"messages":[("user",
                      f"Based on the following search result about '{topic}' "
                      f"pick the most relevant URL and scrape it for deeper content\n\n"
                      f"Search Results:\n{state['search_results'][:800]}")]})
            raw = res['messages'][-1].content
            state['scraped_content'] = raw[0]['text'] if isinstance(raw,list) else raw
            inject_sidebar([2,2,0,0])
            s2.update(label="✅  Reader Agent — complete", state="complete")
        except Exception as e:
            inject_sidebar([2,0,0,0])
            s2.update(label="❌  Reader Agent — failed", state="error")
            st.error(str(e)); st.stop()

    with st.expander("🌐  Scraped Content", expanded=False):
        st.markdown(state['scraped_content'])

    # Step 3
    inject_sidebar([2,2,1,0])
    with st.status("✍️  Writer — drafting report...", expanded=True) as s3:
        try:
            combined = (f"SEARCH RESULTS:\n{state['search_results']}\n\n"
                        f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}")
            state['report'] = writer_chain.invoke({"topic":topic,"research":combined})
            inject_sidebar([2,2,2,0])
            s3.update(label="✅  Writer — report drafted", state="complete")
        except Exception as e:
            inject_sidebar([2,2,0,0])
            s3.update(label="❌  Writer — failed", state="error")
            st.error(str(e)); st.stop()

    # Step 4
    inject_sidebar([2,2,2,1])
    with st.status("🧐  Critic — reviewing report...", expanded=True) as s4:
        try:
            state['feedback'] = critic_chain.invoke({'report':state['report']})
            inject_sidebar([2,2,2,2])
            s4.update(label="✅  Critic — review complete", state="complete")
        except Exception as e:
            inject_sidebar([2,2,2,0])
            s4.update(label="❌  Critic — failed", state="error")
            st.error(str(e)); st.stop()

    # ── Outputs ────────────────────────────────────────────────────────────────
    st.markdown('<div class="section-label">Final Report</div>', unsafe_allow_html=True)
    st.markdown('<div class="report-card">', unsafe_allow_html=True)
    st.markdown(state['report'])
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-label">Critic Feedback</div>', unsafe_allow_html=True)
    st.markdown('<div class="feedback-card">', unsafe_allow_html=True)
    st.markdown(state['feedback'])
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.download_button(
        label="⬇  Download Report as Markdown",
        data=(f"# Research Report: {topic}\n\n"
              f"## Report\n{state['report']}\n\n"
              f"## Critic Feedback\n{state['feedback']}"),
        file_name=f"{topic[:40].replace(' ','_')}_report.md",
        mime="text/markdown",
        use_container_width=True
    )

st.markdown('</div>', unsafe_allow_html=True)