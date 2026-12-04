"""
Modul evaluasi jawaban studi HAZOP.
Membandingkan jawaban pengguna dengan kunci jawaban standar teknik keselamatan proses,
menghitung skor per kategori, serta mendeteksi kesalahan logika umum dalam HAZOP.
"""

import re
from typing import Dict, List, Any


SAFEGUARD_IN_CONSEQUENCE_PATTERNS = [
    r"\bpsv\b",
    r"\bpvrv\b",
    r"\binterlock\b",
    r"\balarm\b",
    r"\bshutoff\b",
    r"\bshutdown\b",
    r"\btahh\b",
    r"\blahh\b",
    r"\bpahh\b",
    r"\btah\b",
    r"\blah\b",
    r"\boperator\s+(menutup|membuka|mematikan|merespons|mengatasi)",
    r"\bdicek\b",
    r"\bterkendali\b",
    r"\baman\s+karena\b",
    r"\btidak\s+(jadi|terjadi)\s+(ledakan|kebakaran|pecah|bocor|tumpah)",
    r"\bditahan\s+(oleh\s+)?(bund|dike|tanggul)",
    r"\bdilepas\s+(oleh\s+|ke\s+)?(psv|flare|pvrv)",
    r"\bsafeguard\b",
    r"\bpengaman\b",
]

RECOMMENDATION_IN_SAFEGUARD_PATTERNS = [
    r"\bsebaiknya\b",
    r"\bperlu\s+(di)?pasang\b",
    r"\bharus\s+(di)?pasang\b",
    r"\btambahkan\b",
    r"\bdisarankan\b",
    r"\brekomendasi\b",
    r"\bpasang\s+baru\b",
]

CAUSE_ONLY_IN_CONSEQUENCE_PATTERNS = [
    r"^\s*(karena|disebabkan\s+oleh|akibat\s+dari)\b",
]


def _normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower())


def _match_keywords(text: str, keywords: List[str]) -> List[str]:
    norm = _normalize(text)
    matched = []
    for kw in keywords:
        if kw.lower() in norm:
            matched.append(kw)
    return matched


def _score_section(user_text: str, keywords: List[str], max_score: int = 25) -> Dict[str, Any]:
    norm = _normalize(user_text)
    if not norm:
        return {
            "score": 0,
            "matched_keywords": [],
            "coverage": 0.0,
            "empty": True,
        }

    matched = _match_keywords(norm, keywords)
    # Minimal 3 konsep kunci untuk mendapatkan skor penuh pada bagian ini
    target_hits = min(3, max(1, len(keywords)))
    ratio = min(1.0, len(matched) / target_hits)

    # Beri poin dasar jika jawaban cukup panjang dan relevan meski sinonim berbeda
    word_count = len(norm.split())
    base_points = 5 if word_count >= 5 else 2
    score = round(base_points + (max_score - base_points) * ratio)
    if len(matched) == 0 and word_count < 4:
        score = min(score, 3)

    return {
        "score": min(max_score, score),
        "matched_keywords": matched,
        "coverage": ratio,
        "empty": False,
    }


def evaluate_hazop_answer(
    user_causes: str,
    user_consequences: str,
    user_safeguards: str,
    user_recommendations: str,
    scenario: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Mengevaluasi 4 kolom input HAZOP terhadap skenario dan kunci jawaban standar.
    Mengembalikan skor total (0-100), skor per bagian, daftar catatan koreksi logika,
    dan ringkasan evaluasi.
    """
    logic_warnings: List[str] = []

    causes_res = _score_section(user_causes, scenario["cause_keywords"], 25)
    cons_res = _score_section(user_consequences, scenario["consequence_keywords"], 25)
    safe_res = _score_section(user_safeguards, scenario["safeguard_keywords"], 25)
    rec_res = _score_section(user_recommendations, scenario["recommendation_keywords"], 25)

    # 1. Cek kesalahan logika: Safeguard dimasukkan ke dalam Consequences
    norm_cons = _normalize(user_consequences)
    if norm_cons:
        found_sg_patterns = [
            pat for pat in SAFEGUARD_IN_CONSEQUENCE_PATTERNS if re.search(pat, norm_cons)
        ]
        if found_sg_patterns:
            penalty = min(12, cons_res["score"])
            cons_res["score"] = max(0, cons_res["score"] - penalty)
            logic_warnings.append(
                "**Kesalahan Logika di Consequences (Safeguard Bias):** Anda menuliskan fungsi pengaman "
                "(seperti PSV, alarm, interlock, bund, atau aksi operator) atau menyebut sistem tetap aman di kolom **Consequences**. "
                "Dalam metodologi HAZOP standar, **Consequences harus dievaluasi secara unmitigated** "
                "(asumsikan seluruh safeguard gagal bekerja) untuk mengetahui tingkat keparahan bahaya maksimum."
            )

        # Cek jika user menulis penyebab saja di Consequences
        if any(re.search(pat, norm_cons) for pat in CAUSE_ONLY_IN_CONSEQUENCE_PATTERNS) and len(cons_res["matched_keywords"]) == 0:
            cons_res["score"] = max(0, cons_res["score"] - 5)
            logic_warnings.append(
                "**Catatan Logika di Consequences:** Jawaban Anda terlihat menjelaskan *penyebab (Cause)*, bukan *dampak akhir (Consequence)*. "
                "Jelaskan dampak fisika/kimia dan keselamatan yang terjadi (misalnya: overpressure, pecahnya bejana, kebakaran, atau ledakan)."
            )

    # 2. Cek kesalahan logika: Kalimat rekomendasi dimasukkan ke Existing Safeguards
    norm_safe = _normalize(user_safeguards)
    if norm_safe:
        if any(re.search(pat, norm_safe) for pat in RECOMMENDATION_IN_SAFEGUARD_PATTERNS):
            penalty = min(8, safe_res["score"])
            safe_res["score"] = max(0, safe_res["score"] - penalty)
            logic_warnings.append(
                "**Kesalahan Logika di Existing Safeguards:** Anda menuliskan usulan/saran peralatan baru "
                "(*'sebaiknya pasang...'*, *'perlu ditambah...'*) pada kolom **Existing Safeguards**. "
                "Kolom ini hanya boleh berisi pengaman yang **sudah terpasang pada desain/P&ID saat ini**, "
                "sedangkan usulan tambahan harus ditulis pada kolom **Recommendations**."
            )

    # 3. Cek kolom kosong
    empty_fields = []
    if causes_res["empty"]:
        empty_fields.append("Causes")
    if cons_res["empty"]:
        empty_fields.append("Consequences")
    if safe_res["empty"]:
        empty_fields.append("Existing Safeguards")
    if rec_res["empty"]:
        empty_fields.append("Recommendations")

    if empty_fields:
        logic_warnings.append(
            f"**Kolom Belum Diisi:** Bagian {', '.join(empty_fields)} masih kosong. "
            "Lengkapi seluruh kolom agar analisis HAZOP komprehensif."
        )

    # 4. Cek jika konsep kunci utama belum tercakup pada bagian yang sudah diisi
    if not causes_res["empty"] and len(causes_res["matched_keywords"]) == 0:
        logic_warnings.append(
            "**Koreksi Causes:** Penyebab yang Anda tuliskan belum menyentuh akar masalah teknis utama pada P&ID "
            "(seperti kegagalan pompa, control valve, sensor, atau gangguan utilitas)."
        )
    if not cons_res["empty"] and len(cons_res["matched_keywords"]) == 0:
        logic_warnings.append(
            "**Koreksi Consequences:** Dampak bahaya utama (seperti runaway, overpressure, vakum/buckling, "
            "kebocoran, kebakaran, atau ledakan) belum teridentifikasi dengan jelas."
        )

    total_score = causes_res["score"] + cons_res["score"] + safe_res["score"] + rec_res["score"]

    if total_score >= 85 and not logic_warnings:
        grade_label = "Sangat Baik (Memenuhi Standar HAZOP)"
        grade_color = "green"
    elif total_score >= 65:
        grade_label = "Cukup Baik (Perlu Penyempurnaan Teknis)"
        grade_color = "blue"
    elif total_score >= 40:
        grade_label = "Perlu Perbaikan Logika & Konsep"
        grade_color = "orange"
    else:
        grade_label = "Kurang Tepat — Tinjau Ulang Kunci Jawaban"
        grade_color = "red"

    return {
        "total_score": total_score,
        "grade_label": grade_label,
        "grade_color": grade_color,
        "breakdown": {
            "Causes": causes_res,
            "Consequences": cons_res,
            "Existing Safeguards": safe_res,
            "Recommendations": rec_res,
        },
        "logic_warnings": logic_warnings,
    }
