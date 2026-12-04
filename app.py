import random
import streamlit as st
import streamlit.components.v1 as components

from data.hazop_cases import HAZOP_SYSTEMS
from utils.evaluator import evaluate_hazop_answer


st.set_page_config(
    page_title="HAZOP Study Trainer | Teknik Keselamatan Proses",
    page_icon="🛡️",
    layout="wide",
)

# Custom CSS untuk tampilan yang bersih dan profesional
st.markdown(
    """
    <style>
    .badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.85rem;
        font-weight: 700;
        margin-right: 8px;
    }
    .badge-gw { background-color: #fee2e2; color: #b91c1c; border: 1px solid #fecaca; }
    .badge-param { background-color: #dbeafe; color: #1d4ed8; border: 1px solid #bfdbfe; }
    .deviation-box {
        background-color: #f8fafc;
        color: #0f172a;
        border-left: 5px solid #dc2626;
        padding: 16px 20px;
        border-radius: 8px;
        margin: 12px 0 20px 0;
    }
    .param-card {
        background-color: #f1f5f9;
        color: #0f172a;
        padding: 10px 14px;
        border-radius: 8px;
        margin-bottom: 8px;
        border: 1px solid #e2e8f0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def init_session_state() -> None:
    system_keys = list(HAZOP_SYSTEMS.keys())
    if "selected_system" not in st.session_state:
        st.session_state.selected_system = system_keys[0]
    if "current_scenario_idx" not in st.session_state:
        scenarios = HAZOP_SYSTEMS[st.session_state.selected_system]["scenarios"]
        st.session_state.current_scenario_idx = random.randrange(len(scenarios))
    if "eval_result" not in st.session_state:
        st.session_state.eval_result = None


def pick_new_scenario(system_key: str) -> None:
    scenarios = HAZOP_SYSTEMS[system_key]["scenarios"]
    current_idx = st.session_state.get("current_scenario_idx", -1)
    if len(scenarios) > 1:
        choices = [i for i in range(len(scenarios)) if i != current_idx]
        st.session_state.current_scenario_idx = random.choice(choices)
    else:
        st.session_state.current_scenario_idx = 0
    st.session_state.eval_result = None
    for field in ("input_causes", "input_consequences", "input_safeguards", "input_recommendations"):
        st.session_state[field] = ""


init_session_state()

# Header Aplikasi
st.title("🛡️ Aplikasi Latihan Studi HAZOP Interaktif")
st.caption(
    "Hazard and Operability Study (HAZOP) Trainer — Analisis penyimpangan proses kimia, "
    "evaluasi konsekuensi unmitigated, dan tinjauan safeguard standar."
)

# Sidebar: Pemilihan Sistem Proses
with st.sidebar:
    st.header("1. Pilih Studi Kasus Proses")
    system_keys = list(HAZOP_SYSTEMS.keys())
    selected_key = st.radio(
        "Sistem Proses Kimia:",
        options=system_keys,
        format_func=lambda k: HAZOP_SYSTEMS[k]["name"],
        index=system_keys.index(st.session_state.selected_system),
    )

    if selected_key != st.session_state.selected_system:
        st.session_state.selected_system = selected_key
        st.session_state.current_scenario_idx = -1
        pick_new_scenario(selected_key)
        st.rerun()

    st.divider()
    st.markdown("### Panduan Singkat HAZOP")
    st.markdown(
        "- **Guide Word:** `No`, `More`, `Less`, `Reverse`\n"
        "- **Parameter:** `Flow`, `Pressure`, `Temperature`, `Level`\n"
        "- **Consequences:** Wajib **unmitigated** (asumsikan *semua* safeguard gagal).\n"
        "- **Existing Safeguards:** Hanya alat/prosedur yang sudah ada di P&ID.\n"
        "- **Recommendations:** Usulan tambahan bila proteksi belum memadai."
    )

system_data = HAZOP_SYSTEMS[st.session_state.selected_system]
scenarios = system_data["scenarios"]
scenario = scenarios[st.session_state.current_scenario_idx]

# Bagian 1: Deskripsi Sistem, Parameter Operasi, dan Diagram Skematik
st.subheader(f"📋 Sistem Terpilih: {system_data['name']}")
col_desc, col_params = st.columns([1.2, 1])

with col_desc:
    st.markdown(f"**Kategori:** {system_data['category']}")
    st.write(system_data["description"])
    with st.expander("Lihat Daftar Safeguard Terpasang pada P&ID", expanded=False):
        for sg in system_data["existing_system_safeguards"]:
            st.markdown(f"- {sg}")

with col_params:
    st.markdown("**Parameter Operasi Normal:**")
    for param_name, param_val in system_data["normal_parameters"].items():
        st.markdown(
            f"<div class='param-card'><strong>{param_name}:</strong> {param_val}</div>",
            unsafe_allow_html=True,
        )

st.markdown("**Diagram Skematik P&ID Sederhana:**")
components.html(system_data["svg_diagram"], height=415, scrolling=False)

st.divider()

# Bagian 2: Skenario Penyimpangan (Deviation) Acak
col_dev_title, col_dev_btn = st.columns([3, 1])
with col_dev_title:
    st.subheader("2. Skenario Penyimpangan (Deviation)")
with col_dev_btn:
    if st.button("🎲 Acak Skenario Baru", use_container_width=True):
        pick_new_scenario(st.session_state.selected_system)
        st.rerun()

st.markdown(
    f"""
    <div class="deviation-box">
        <div style="margin-bottom:8px;">
            <span class="badge badge-gw">Guide Word: {scenario['guide_word']}</span>
            <span class="badge badge-param">Parameter: {scenario['parameter']}</span>
        </div>
        <h4 style="margin:4px 0 6px 0; color:#0f172a;">{scenario['deviation']}</h4>
        <p style="margin:0; color:#334155;">{scenario['context_note']}</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Bagian 3: Lembar Kerja Input User
st.subheader("3. Lembar Kerja Analisis HAZOP")
st.info(
    "Isilah seluruh kolom di bawah ini berdasarkan P&ID dan skenario penyimpangan di atas. "
    "**Penting:** Untuk kolom *Consequences*, asumsikan **unmitigated (tanpa safeguard)**."
)

col_in1, col_in2 = st.columns(2)
with col_in1:
    user_causes = st.text_area(
        "Causes (Penyebab Penyimpangan)",
        key="input_causes",
        height=130,
        placeholder="Contoh: Pompa cooling water trip, control valve TV-101 fail-closed, atau pipa tersumbat...",
    )
    user_safeguards = st.text_area(
        "Existing Safeguards (Pengaman yang Sudah Ada)",
        key="input_safeguards",
        height=130,
        placeholder="Contoh: TAHH-101 mematikan umpan, PSV-101 melepas tekanan ke flare...",
    )

with col_in2:
    user_consequences = st.text_area(
        "Consequences (Dampak Unmitigated / Tanpa Safeguard)",
        key="input_consequences",
        height=130,
        placeholder="Contoh: Suhu reaktor naik memicu thermal runaway, tekanan melampaui desain hingga bejana pecah dan terjadi ledakan...",
    )
    user_recommendations = st.text_area(
        "Recommendations (Rekomendasi Perbaikan Tambahan)",
        key="input_recommendations",
        height=130,
        placeholder="Contoh: Pasang sistem quench otomatis, ubah TV-101 menjadi Fail-Open, atau tambah pompa cadangan...",
    )

if st.button("✅ Evaluasi Jawaban", type="primary", use_container_width=True):
    st.session_state.eval_result = evaluate_hazop_answer(
        user_causes=user_causes,
        user_consequences=user_consequences,
        user_safeguards=user_safeguards,
        user_recommendations=user_recommendations,
        scenario=scenario,
    )

# Bagian 4: Hasil Evaluasi & Perbandingan Kunci Jawaban
if st.session_state.eval_result is not None:
    res = st.session_state.eval_result
    st.divider()
    st.subheader("4. Hasil Evaluasi & Catatan Koreksi")

    score_col, grade_col = st.columns([1, 2])
    with score_col:
        st.metric(label="Skor Total HAZOP", value=f"{res['total_score']} / 100")
        st.progress(res["total_score"] / 100)
    with grade_col:
        color = res["grade_color"]
        if color == "green":
            st.success(f"**Predikat:** {res['grade_label']}")
        elif color == "blue":
            st.info(f"**Predikat:** {res['grade_label']}")
        elif color == "orange":
            st.warning(f"**Predikat:** {res['grade_label']}")
        else:
            st.error(f"**Predikat:** {res['grade_label']}")

    # Rincian Skor per Bagian
    b_cols = st.columns(4)
    for idx, (section_name, sec_data) in enumerate(res["breakdown"].items()):
        with b_cols[idx]:
            st.metric(label=section_name, value=f"{sec_data['score']} / 25")

    # Catatan Koreksi Logika
    if res["logic_warnings"]:
        st.markdown("#### ⚠️ Catatan Koreksi Logika & Kelengkapan")
        for warn in res["logic_warnings"]:
            st.warning(warn)
    else:
        st.success("Logika analisis HAZOP Anda sudah tepat (tidak ada bias safeguard pada Consequences atau kesalahan penempatan komponen).")

    # Perbandingan Kunci Jawaban Standar
    st.markdown("#### 📖 Kunci Jawaban Standar Teknik Keselamatan Proses")
    k1, k2 = st.columns(2)
    with k1:
        st.markdown("**Causes (Penyebab Standar):**")
        for c in scenario["causes"]:
            st.markdown(f"- {c}")

        st.markdown("**Existing Safeguards (Pengaman Terpasang):**")
        for s in scenario["safeguards"]:
            st.markdown(f"- {s}")

    with k2:
        st.markdown("**Consequences (Unmitigated / Tanpa Safeguard):**")
        st.info(scenario["consequences"])

        st.markdown("**Recommendations (Rekomendasi Tambahan):**")
        for r in scenario["recommendations"]:
            st.markdown(f"- {r}")
