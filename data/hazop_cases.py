"""
Data studi kasus HAZOP (Hazard and Operability Study) untuk 3 sistem proses kimia umum.
Setiap sistem memiliki deskripsi proses, parameter operasi normal, diagram skematik SVG,
dan kumpulan skenario penyimpangan (Deviation) berbasis Guide Word x Parameter.
"""

HAZOP_SYSTEMS = {
    "cstr_reactor": {
        "name": "CSTR Exothermic Reactor (R-101)",
        "short_name": "CSTR Exothermic Reactor",
        "category": "Reaktor Kimia Eksotermis",
        "description": (
            "Reaktor tangki berpengaduk kontinu (Continuous Stirred Tank Reactor / CSTR) "
            "berkapasitas 5.000 liter untuk reaksi polimerisasi/nitrasi fase cair yang bersifat "
            "sangat eksotermis. Reaktan A dan B dipompakan secara kontinu ke dalam reaktor R-101. "
            "Panas reaksi dibuang melalui jaket pendingin menggunakan Cooling Water (CW) yang diatur "
            "oleh Temperature Indicating Controller (TIC-101) dan control valve TV-101."
        ),
        "normal_parameters": {
            "Suhu Operasi": "85 °C (Batas atas aman: 105 °C)",
            "Tekanan Operasi": "2.5 barg (Desain maks: 6.0 barg)",
            "Aliran Umpan (Feed)": "1.200 kg/jam (FIC-101)",
            "Aliran Cooling Water": "3.500 kg/jam @ 28 °C",
            "Level Cairan": "70% (LIC-101)",
        },
        "existing_system_safeguards": [
            "TIC-101 & TV-101 (Kontrol suhu otomatis pada aliran Cooling Water)",
            "TAHH-101 (Temperature Alarm High-High @ 100 °C + Emergency Shutoff Feed)",
            "PSV-101 (Pressure Safety Valve @ 5.5 barg ke sistem flare/scrubber)",
            "LIC-101 & LAH-101 (Kontrol dan alarm level reaktor)",
            "Interlock pengaduk M-101 dengan pompa umpan (jika pengaduk mati, umpan berhenti)",
        ],
        "svg_diagram": """
<svg viewBox="0 0 760 390" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff;border-radius:10px;border:1px solid #dce3ea;font-family:Arial,sans-serif;">
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b"/>
    </marker>
    <marker id="arrow-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0284c7"/>
    </marker>
  </defs>

  <!-- Title -->
  <text x="20" y="26" font-size="14" font-weight="bold" fill="#0f172a">P&amp;ID Skematik: CSTR Exothermic Reactor (R-101)</text>

  <!-- Feed Line -->
  <line x1="30" y1="120" x2="290" y2="120" stroke="#1e293b" stroke-width="2.5" marker-end="url(#arrow)"/>
  <text x="30" y="108" font-size="11" font-weight="bold" fill="#334155">Reaktan A + B</text>
  <text x="30" y="138" font-size="10" fill="#64748b">1.200 kg/jam</text>

  <!-- Feed Pump P-101 -->
  <circle cx="110" cy="120" r="16" fill="#f8fafc" stroke="#1e293b" stroke-width="2"/>
  <polygon points="104,112 120,120 104,128" fill="#1e293b"/>
  <text x="95" y="150" font-size="10" font-weight="bold" fill="#1e293b">P-101</text>

  <!-- FIC-101 -->
  <circle cx="195" cy="70" r="16" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.8"/>
  <text x="195" y="68" font-size="9" font-weight="bold" text-anchor="middle" fill="#1d4ed8">FIC</text>
  <text x="195" y="79" font-size="9" text-anchor="middle" fill="#1d4ed8">101</text>
  <line x1="195" y1="86" x2="195" y2="120" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="3,2"/>
  <!-- Control Valve FV-101 -->
  <polygon points="185,112 195,120 185,128" fill="#fff" stroke="#1e293b" stroke-width="1.5"/>
  <polygon points="205,112 195,120 205,128" fill="#fff" stroke="#1e293b" stroke-width="1.5"/>
  <text x="182" y="142" font-size="9" fill="#334155">FV-101</text>

  <!-- Cooling Jacket (Outer) -->
  <rect x="285" y="135" width="170" height="175" rx="12" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
  <!-- Reactor Vessel R-101 (Inner) -->
  <rect x="300" y="95" width="140" height="200" rx="18" fill="#fef3c7" stroke="#0f172a" stroke-width="2.5"/>
  <!-- Liquid level -->
  <rect x="302" y="155" width="136" height="138" rx="14" fill="#fde68a" opacity="0.85"/>
  <line x1="302" y1="155" x2="438" y2="155" stroke="#b45309" stroke-width="1.5" stroke-dasharray="5,3"/>
  <text x="370" y="215" font-size="13" font-weight="bold" text-anchor="middle" fill="#0f172a">R-101</text>
  <text x="370" y="232" font-size="10" text-anchor="middle" fill="#475569">85 °C | 2.5 barg</text>
  <text x="370" y="246" font-size="10" text-anchor="middle" fill="#475569">Level: 70%</text>

  <!-- Agitator M-101 -->
  <rect x="358" y="55" width="24" height="20" rx="3" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.8"/>
  <text x="370" y="69" font-size="9" font-weight="bold" text-anchor="middle" fill="#0f172a">M-101</text>
  <line x1="370" y1="75" x2="370" y2="265" stroke="#0f172a" stroke-width="2.2"/>
  <line x1="342" y1="265" x2="398" y2="265" stroke="#0f172a" stroke-width="3"/>

  <!-- PSV-101 on top -->
  <polyline points="415,95 415,52 475,52" fill="none" stroke="#dc2626" stroke-width="2" marker-end="url(#arrow)"/>
  <circle cx="415" cy="68" r="11" fill="#fee2e2" stroke="#dc2626" stroke-width="1.8"/>
  <text x="415" y="71" font-size="7.5" font-weight="bold" text-anchor="middle" fill="#dc2626">PSV</text>
  <text x="480" y="56" font-size="10" font-weight="bold" fill="#dc2626">Ke Flare / Scrubber (5.5 barg)</text>

  <!-- TIC-101 / TAHH-101 -->
  <circle cx="515" cy="145" r="18" fill="#fef2f2" stroke="#dc2626" stroke-width="1.8"/>
  <text x="515" y="142" font-size="8.5" font-weight="bold" text-anchor="middle" fill="#dc2626">TIC/TAHH</text>
  <text x="515" y="153" font-size="8.5" text-anchor="middle" fill="#dc2626">101</text>
  <line x1="440" y1="145" x2="497" y2="145" stroke="#dc2626" stroke-width="1.3" stroke-dasharray="3,2"/>

  <!-- Cooling Water Inlet -->
  <polyline points="590,275 455,275" fill="none" stroke="#0284c7" stroke-width="2.5" marker-end="url(#arrow-blue)"/>
  <text x="600" y="272" font-size="11" font-weight="bold" fill="#0284c7">CW Supply (28 °C)</text>
  <text x="600" y="286" font-size="10" fill="#64748b">3.500 kg/jam</text>
  <!-- TV-101 -->
  <polygon points="505,267 515,275 505,283" fill="#fff" stroke="#0284c7" stroke-width="1.5"/>
  <polygon points="525,267 515,275 525,283" fill="#fff" stroke="#0284c7" stroke-width="1.5"/>
  <text x="502" y="298" font-size="9" font-weight="bold" fill="#0284c7">TV-101</text>
  <line x1="515" y1="163" x2="515" y2="275" stroke="#0284c7" stroke-width="1.2" stroke-dasharray="3,2"/>

  <!-- Cooling Water Return -->
  <polyline points="285,165 230,165 230,220" fill="none" stroke="#0284c7" stroke-width="2.2" marker-end="url(#arrow-blue)"/>
  <text x="160" y="236" font-size="10" font-weight="bold" fill="#0284c7">CW Return (40 °C)</text>

  <!-- Product Outlet -->
  <polyline points="370,295 370,345 550,345" fill="none" stroke="#1e293b" stroke-width="2.5" marker-end="url(#arrow)"/>
  <text x="558" y="349" font-size="11" font-weight="bold" fill="#334155">Produk ke Tangki Penampung</text>

  <!-- LIC-101 -->
  <circle cx="245" cy="285" r="16" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.8"/>
  <text x="245" y="283" font-size="9" font-weight="bold" text-anchor="middle" fill="#1d4ed8">LIC</text>
  <text x="245" y="294" font-size="9" text-anchor="middle" fill="#1d4ed8">101</text>
  <line x1="261" y1="285" x2="300" y2="285" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="3,2"/>
  <line x1="245" y1="301" x2="245" y2="345" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="3,2"/>
  <line x1="245" y1="345" x2="370" y2="345" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="3,2"/>
</svg>
""",
        "scenarios": [
            {
                "id": "cstr_no_flow_cw",
                "guide_word": "No",
                "parameter": "Flow",
                "deviation": "No Flow (Aliran Cooling Water ke Jaket Pendingin)",
                "context_note": "Terjadi kehilangan aliran air pendingin (CW) ke jaket reaktor R-101 saat reaksi eksotermis berlangsung.",
                "causes": [
                    "Pompa Cooling Water trip atau mati total",
                    "Control valve TV-101 gagal menutup (fail-closed) atau sumbatan total pada jalur CW",
                    "Kegagalan suplai listrik atau udara instrumen ke TV-101",
                ],
                "cause_keywords": ["pompa", "trip", "tv-101", "valve", "tutup", "fail", "sumbat", "cooling", "listrik", "mati", "udara"],
                "consequences": (
                    "Panas reaksi eksotermis tidak dapat dibuang sehingga suhu reaktor R-101 meningkat tajam, "
                    "memicu reaksi tak terkendali (thermal runaway). Tekanan uap meningkat drastis melampaui tekanan desain, "
                    "yang dapat menyebabkan pecahnya bejana reaktor (vessel rupture), pelepasan bahan kimia beracun/mudah terbakar, dan ledakan."
                ),
                "consequence_keywords": ["runaway", "suhu naik", "panas", "tekanan naik", "overpressure", "pecah", "rupture", "ledakan", "kebakaran", "pelepasan"],
                "safeguards": [
                    "TAHH-101 (Alarm suhu tinggi-tinggi @ 100 °C yang memicu Emergency Shutoff aliran umpan reaktan)",
                    "PSV-101 (Pressure Safety Valve @ 5.5 barg untuk melepas tekanan berlebih ke flare/scrubber)",
                    "TIC-101 memberi indikasi kenaikan suhu kepada operator di ruang kontrol",
                ],
                "safeguard_keywords": ["tahh", "alarm", "shutoff", "interlock", "psv", "safety valve", "tic", "operator"],
                "recommendations": [
                    "Pasang sistem SIL-rated Emergency Cooling / Quench System otomatis jika suhu melewati batas kritis",
                    "Gunakan control valve TV-101 tipe Fail-Open (FO) saat kehilangan udara instrumen",
                    "Sediakan pompa Cooling Water cadangan (standby pump) dengan auto-start saat tekanan header turun",
                ],
                "recommendation_keywords": ["fail-open", "quench", "cadangan", "standby", "sil", "sis", "interlock", "flow switch", "alarm"],
            },
            {
                "id": "cstr_more_temp",
                "guide_word": "More",
                "parameter": "Temperature",
                "deviation": "More Temperature (Suhu Reaktor R-101 Melebihi 85 °C)",
                "context_note": "Suhu di dalam bejana reaktor R-101 naik di atas titik operasi normal 85 °C.",
                "causes": [
                    "Aliran Cooling Water berkurang akibat fouling pada jaket atau kesalahan TIC-101",
                    "Konsentrasi reaktan umpan terlalu tinggi atau laju umpan berlebih sehingga panas reaksi meningkat",
                    "Kegagalan pengaduk M-101 sehingga perpindahan panas ke jaket terganggu (terbentuk hot spot)",
                ],
                "cause_keywords": ["cooling", "fouling", "tic", "umpan", "konsentrasi", "pengaduk", "agitator", "m-101", "hot spot"],
                "consequences": (
                    "Laju reaksi meningkat secara eksponensial (hukum Arrhenius), menyebabkan thermal runaway, "
                    "penguapan mendadak cairan reaktor, overpressure, pecahnya reaktor (rupture), serta potensi ledakan dan paparan bahan berbahaya."
                ),
                "consequence_keywords": ["runaway", "laju reaksi", "overpressure", "uap", "pecah", "rupture", "ledakan", "kebakaran"],
                "safeguards": [
                    "TIC-101 membuka TV-101 lebih lebar untuk menambah aliran Cooling Water",
                    "TAHH-101 membunyikan alarm dan menghentikan aliran umpan (Emergency Shutoff)",
                    "PSV-101 melepas tekanan berlebih ke flare/scrubber",
                ],
                "safeguard_keywords": ["tic", "tv-101", "tahh", "alarm", "shutoff", "psv", "interlock"],
                "recommendations": [
                    "Tambahkan sensor suhu independen (redundant temperature transmitter) untuk sistem SIS/TAHH-101",
                    "Lakukan pembersihan berkala (preventive maintenance) pada jaket pendingin untuk mencegah fouling",
                    "Pasang inhibitor injection / emergency quench system otomatis pada R-101",
                ],
                "recommendation_keywords": ["redundant", "independen", "sis", "quench", "inhibitor", "maintenance", "fouling"],
            },
            {
                "id": "cstr_more_flow_feed",
                "guide_word": "More",
                "parameter": "Flow",
                "deviation": "More Flow (Aliran Umpan Reaktan ke R-101 Berlebih)",
                "context_note": "Laju alir reaktan A + B melalui FV-101 melebihi 1.200 kg/jam.",
                "causes": [
                    "Control valve FV-101 gagal membuka penuh (fail-open) atau bypass valve terbuka",
                    "Kesalahan kalibrasi atau malfungsi pada controller FIC-101",
                    "Tekanan discharge pompa P-101 meningkat di luar batas normal",
                ],
                "cause_keywords": ["fv-101", "fic-101", "valve", "terbuka", "bypass", "kalibrasi", "pompa", "p-101"],
                "consequences": (
                    "Kelebihan reaktan menyebabkan panas reaksi yang dilepaskan melebihi kapasitas pendinginan jaket, "
                    "memicu kenaikan suhu (thermal runaway) dan level reaktor naik hingga meluap (overfill) melalui jalur vent/PSV, "
                    "mengakibatkan overpressure, pecahnya reaktor, dan tumpahan bahan kimia berbahaya."
                ),
                "consequence_keywords": ["panas", "runaway", "suhu naik", "overfill", "meluap", "overpressure", "pecah", "tumpahan"],
                "safeguards": [
                    "FIC-101 mengatur bukaan FV-101 agar aliran kembali ke 1.200 kg/jam",
                    "LAH-101 / LIC-101 mendeteksi kenaikan level berlebih",
                    "TAHH-101 dan PSV-101 melindungi reaktor dari suhu dan tekanan berlebih",
                ],
                "safeguard_keywords": ["fic", "lic", "lah", "tahh", "psv", "alarm"],
                "recommendations": [
                    "Tambahkan Flow Alarm High-High (FAHH-101) yang terhubung dengan interlock untuk mematikan pompa P-101",
                    "Pasang restriction orifice pada jalur umpan untuk membatasi aliran maksimum secara mekanis",
                ],
                "recommendation_keywords": ["fahh", "interlock", "orifice", "pompa", "p-101", "shutoff"],
            },
            {
                "id": "cstr_less_level",
                "guide_word": "Less",
                "parameter": "Level",
                "deviation": "Less Level (Level Cairan di R-101 Terlalu Rendah)",
                "context_note": "Level cairan di dalam reaktor R-101 turun jauh di bawah 70%.",
                "causes": [
                    "Pompa umpan P-101 mati atau aliran umpan terhenti tanpa penutupan aliran produk",
                    "Control valve outlet produk gagal terbuka penuh atau kebocoran pada bagian bawah reaktor",
                    "Kegagalan sensor level LIC-101 memberi sinyal palsu tinggi",
                ],
                "cause_keywords": ["pompa", "umpan", "outlet", "valve", "bocor", "lic-101", "sensor"],
                "consequences": (
                    "Luas perpindahan panas dengan jaket pendingin berkurang drastis dan bilah pengaduk M-101 dapat terekspos "
                    "atau berputar tanpa beban cair yang cukup (kavitasi/kerusakan mekanis). Konsentrasi reaktan lokal dapat memicu hot spot, "
                    "dan pompa produk hilir dapat mengalami dry-running serta kerusakan seal yang memicu kebocoran bahan mudah terbakar."
                ),
                "consequence_keywords": ["perpindahan panas", "pengaduk", "hot spot", "dry", "kavitasi", "kerusakan", "bocor", "kualitas"],
                "safeguards": [
                    "LIC-101 mengontrol aliran keluar produk untuk menjaga level di 70%",
                    "Indikator level di ruang kontrol dipantau oleh operator",
                ],
                "safeguard_keywords": ["lic", "kontrol", "indikator", "operator"],
                "recommendations": [
                    "Pasang Level Alarm Low-Low (LALL-101) dengan interlock untuk menutup katup outlet dan mematikan pengaduk/pompa hilir",
                    "Tambahkan level transmitter independen sebagai verifikasi silang terhadap LIC-101",
                ],
                "recommendation_keywords": ["lall", "alarm", "interlock", "tutup", "transmitter", "independen"],
            },
            {
                "id": "cstr_more_pressure",
                "guide_word": "More",
                "parameter": "Pressure",
                "deviation": "More Pressure (Tekanan Reaktor R-101 Melebihi 2.5 barg)",
                "context_note": "Tekanan di ruang uap reaktor R-101 meningkat mendekati atau melampaui batas desain 6.0 barg.",
                "causes": [
                    "Thermal runaway akibat kegagalan pendinginan sehingga terbentuk uap/gas reaksi berlebih",
                    "Penyumbatan pada jalur keluar produk atau jalur vent",
                    "Pengisian gas inert/umpan bertekanan tinggi secara berlebihan",
                ],
                "cause_keywords": ["runaway", "uap", "gas", "sumbat", "vent", "pendinginan", "umpan"],
                "consequences": (
                    "Jika tekanan melampaui kekuatan mekanis bejana (>6.0 barg), reaktor R-101 dapat mengalami pecah katastropik (catastrophic rupture), "
                    "menyebabkan gelombang kejut ledakan (blast wave), proyektil serpihan logam, dan pelepasan massa bahan kimia beracun/flammable."
                ),
                "consequence_keywords": ["pecah", "rupture", "ledakan", "blast", "proyektil", "kebakaran", "pelepasan", "korban"],
                "safeguards": [
                    "PSV-101 diset pada 5.5 barg untuk melepas tekanan ke flare/scrubber",
                    "TAHH-101 menghentikan umpan jika kenaikan tekanan disebabkan oleh kenaikan suhu",
                ],
                "safeguard_keywords": ["psv", "flare", "scrubber", "tahh", "shutoff"],
                "recommendations": [
                    "Pasang Pressure Transmitter dengan Pressure Alarm High-High (PAHH-101) untuk ESD (Emergency Shutdown)",
                    "Pertimbangkan pemasangan rupture disc seri dengan PSV-101 jika fluida berisiko menyumbat PSV (polimerisasi)",
                ],
                "recommendation_keywords": ["pahh", "esd", "pressure transmitter", "rupture disc", "alarm"],
            },
            {
                "id": "cstr_reverse_flow",
                "guide_word": "Reverse",
                "parameter": "Flow",
                "deviation": "Reverse Flow (Aliran Balik dari Reaktor ke Jalur Umpan)",
                "context_note": "Fluida dari dalam R-101 (2.5 barg, 85 °C) mengalir balik menuju pompa P-101 dan tangki umpan.",
                "causes": [
                    "Pompa umpan P-101 mati mendadak sementara tekanan reaktor R-101 lebih tinggi dari jalur umpan",
                    "Check valve pada discharge P-101 gagal menutup (stuck open) atau tidak berfungsi",
                    "Kenaikan tekanan mendadak di R-101 melebihi tekanan discharge pompa",
                ],
                "cause_keywords": ["pompa", "p-101", "mati", "check valve", "stuck", "tekanan reaktor"],
                "consequences": (
                    "Campuran reaktif bersuhu tinggi dari R-101 masuk ke tangki penyimpanan umpan A/B, "
                    "memicu reaksi eksotermis tak terkendali di tangki umpan yang tidak memiliki jaket pendingin, "
                    "berpotensi menyebabkan overpressure, pecahnya tangki umpan, dan kebakaran/ledakan."
                ),
                "consequence_keywords": ["tangki umpan", "kontaminasi", "reaksi", "runaway", "overpressure", "pecah", "kebakaran", "ledakan"],
                "safeguards": [
                    "Check valve pada jalur discharge pompa P-101",
                    "FV-101 dapat menutup ketika perintah stop diterima sistem kontrol",
                ],
                "safeguard_keywords": ["check valve", "fv-101", "non-return"],
                "recommendations": [
                    "Pasang double check valve atau automated block valve (XV) yang langsung menutup saat P-101 trip",
                    "Tambahkan Flow Reverse / Low Flow interlock pada FIC-101 untuk menutup katup isolasi umpan",
                ],
                "recommendation_keywords": ["double check", "block valve", "xv", "interlock", "isolasi", "trip"],
            },
        ],
    },
    "gasoline_tank": {
        "name": "Gasoline Storage Tank (T-201)",
        "short_name": "Tangki Gasoline",
        "category": "Tangki Penyimpanan Bahan Mudah Terbakar",
        "description": (
            "Tangki penyimpanan atmosferik beratap tetap (Fixed-Roof Atmospheric Tank) berkapasitas 2.000 m³ "
            "untuk menyimpan gasoline (bensin). Ruang uap (vapor space) di atas cairan dijaga dengan sistem "
            "Nitrogen Blanketing (PIC-201) untuk mencegah masuknya udara/oksigen dan menghindari atmosfer mudah meledak. "
            "Tangki dilengkapi Pressure/Vacuum Relief Valve (PVRV-201) dan Flame Arrester (FA-201)."
        ),
        "normal_parameters": {
            "Suhu Operasi": "30 °C (Ambient)",
            "Tekanan Operasi": "0.02 barg (20 mbar, N₂ blanket)",
            "Aliran Pengisian / Keluar": "50 m³/jam",
            "Level Operasi": "65% (Batas tinggi: 85%, rendah: 15%)",
            "Kapasitas Tangki": "2.000 m³ (Desain: -5 mbar s.d. +50 mbar)",
        },
        "existing_system_safeguards": [
            "LIC-201 & LAH-201 (Indikator dan alarm level tinggi @ 85%)",
            "PIC-201 (Regulator tekanan Nitrogen Blanketing)",
            "PVRV-201 (Pressure/Vacuum Relief Valve untuk proteksi overpressure & vakum)",
            "FA-201 (Flame Arrester pada jalur vent)",
            "Bund / Dike Wall (Tanggul penahan tumpahan berkapasitas 110% volume tangki)",
        ],
        "svg_diagram": """
<svg viewBox="0 0 760 390" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff;border-radius:10px;border:1px solid #dce3ea;font-family:Arial,sans-serif;">
  <defs>
    <marker id="arrow2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b"/>
    </marker>
  </defs>

  <text x="20" y="26" font-size="14" font-weight="bold" fill="#0f172a">P&amp;ID Skematik: Gasoline Storage Tank (T-201)</text>

  <!-- Bund / Dike Wall -->
  <polyline points="200,290 200,340 560,340 560,290" fill="none" stroke="#64748b" stroke-width="4"/>
  <text x="380" y="362" font-size="10" font-weight="bold" text-anchor="middle" fill="#475569">Bund / Dike Wall (Kapasitas 110%)</text>

  <!-- Tank T-201 -->
  <path d="M 250,120 L 380,85 L 510,120 L 510,320 L 250,320 Z" fill="#f8fafc" stroke="#0f172a" stroke-width="2.5"/>
  <!-- Liquid Gasoline -->
  <rect x="252" y="185" width="256" height="133" fill="#fed7aa" opacity="0.85"/>
  <line x1="252" y1="185" x2="508" y2="185" stroke="#ea580c" stroke-width="1.5" stroke-dasharray="5,3"/>
  <text x="380" y="245" font-size="14" font-weight="bold" text-anchor="middle" fill="#0f172a">T-201 (Gasoline)</text>
  <text x="380" y="264" font-size="10" text-anchor="middle" fill="#475569">30 °C | 0.02 barg | Level: 65%</text>
  <text x="380" y="150" font-size="10" font-weight="bold" text-anchor="middle" fill="#0284c7">N₂ Vapor Space</text>

  <!-- Feed Line -->
  <line x1="30" y1="150" x2="250" y2="150" stroke="#1e293b" stroke-width="2.5" marker-end="url(#arrow2)"/>
  <text x="30" y="138" font-size="11" font-weight="bold" fill="#334155">Gasoline Inlet</text>
  <text x="30" y="168" font-size="10" fill="#64748b">50 m³/jam</text>
  <circle cx="115" cy="150" r="15" fill="#f8fafc" stroke="#1e293b" stroke-width="2"/>
  <polygon points="109,143 124,150 109,157" fill="#1e293b"/>
  <text x="100" y="178" font-size="10" font-weight="bold" fill="#1e293b">P-201</text>

  <!-- N2 Blanketing -->
  <polyline points="110,70 295,70 295,108" fill="none" stroke="#0284c7" stroke-width="2" marker-end="url(#arrow2)"/>
  <text x="30" y="74" font-size="10" font-weight="bold" fill="#0284c7">N₂ Supply</text>
  <circle cx="195" cy="70" r="15" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.8"/>
  <text x="195" y="68" font-size="8.5" font-weight="bold" text-anchor="middle" fill="#1d4ed8">PIC</text>
  <text x="195" y="79" font-size="8.5" text-anchor="middle" fill="#1d4ed8">201</text>

  <!-- PVRV-201 + FA-201 -->
  <polyline points="435,100 435,50 510,50" fill="none" stroke="#dc2626" stroke-width="2" marker-end="url(#arrow2)"/>
  <rect x="423" y="64" width="24" height="18" rx="3" fill="#fee2e2" stroke="#dc2626" stroke-width="1.6"/>
  <text x="435" y="76" font-size="7.5" font-weight="bold" text-anchor="middle" fill="#dc2626">PVRV</text>
  <rect x="462" y="41" width="24" height="18" rx="3" fill="#fef3c7" stroke="#d97706" stroke-width="1.5"/>
  <text x="474" y="53" font-size="7.5" font-weight="bold" text-anchor="middle" fill="#b45309">FA</text>
  <text x="518" y="54" font-size="10" font-weight="bold" fill="#dc2626">Vent / Vacuum Relief</text>

  <!-- LIC-201 / LAH-201 -->
  <circle cx="575" cy="210" r="18" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.8"/>
  <text x="575" y="207" font-size="8" font-weight="bold" text-anchor="middle" fill="#1d4ed8">LIC/LAH</text>
  <text x="575" y="218" font-size="8" text-anchor="middle" fill="#1d4ed8">201</text>
  <line x1="510" y1="210" x2="557" y2="210" stroke="#1d4ed8" stroke-width="1.3" stroke-dasharray="3,2"/>

  <!-- Outlet Line -->
  <line x1="510" y1="300" x2="710" y2="300" stroke="#1e293b" stroke-width="2.5" marker-end="url(#arrow2)"/>
  <circle cx="620" cy="300" r="15" fill="#f8fafc" stroke="#1e293b" stroke-width="2"/>
  <polygon points="614,293 629,300 614,307" fill="#1e293b"/>
  <text x="605" y="328" font-size="10" font-weight="bold" fill="#1e293b">P-202</text>
  <text x="648" y="288" font-size="10" font-weight="bold" fill="#334155">Ke Distribusi</text>
</svg>
""",
        "scenarios": [
            {
                "id": "tank_more_level",
                "guide_word": "More",
                "parameter": "Level",
                "deviation": "More Level (Pengisian Berlebih / Overfill pada T-201)",
                "context_note": "Level gasoline di dalam tangki T-201 naik melampaui 85% hingga penuh.",
                "causes": [
                    "Kegagalan sensor/indikator level LIC-201 (stuck atau terbaca lebih rendah dari aktual)",
                    "Kesalahan operator membiarkan pompa pengisian P-201 menyala terlalu lama",
                    "Aliran masuk melebihi aliran keluar secara terus-menerus",
                ],
                "cause_keywords": ["lic-201", "sensor", "operator", "pompa", "p-201", "pengisian", "stuck"],
                "consequences": (
                    "Gasoline meluap (overfill) keluar melalui atap tangki atau vent PVRV-201, membentuk genangan cairan "
                    "dan awan uap mudah terbakar (vapor cloud) di area sekitar tangki. Jika bertemu sumber penyalaan (ignition source), "
                    "terjadi kebakaran kolam (pool fire) atau Vapor Cloud Explosion (VCE) yang fatal dan merusak fasilitas."
                ),
                "consequence_keywords": ["meluap", "overfill", "tumpah", "uap", "vapor cloud", "kebakaran", "pool fire", "ledakan", "vce", "ignition"],
                "safeguards": [
                    "LIC-201 dan LAH-201 (Level Alarm High @ 85%) memperingatkan operator",
                    "Bund / Dike wall menahan tumpahan cairan agar tidak menyebar luas",
                ],
                "safeguard_keywords": ["lic", "lah", "alarm", "bund", "dike", "tanggul", "operator"],
                "recommendations": [
                    "Pasang Independent Level Alarm High-High (LAHH-201) yang terhubung ke ESD valve untuk menghentikan pompa P-201 secara otomatis (API 2350)",
                    "Tambahkan sistem deteksi gas (flammable gas detector) di dalam area bund",
                ],
                "recommendation_keywords": ["lahh", "independen", "auto", "interlock", "esd", "api 2350", "gas detector", "p-201"],
            },
            {
                "id": "tank_less_pressure",
                "guide_word": "Less",
                "parameter": "Pressure",
                "deviation": "Less Pressure (Kondisi Vakum di dalam Tangki T-201)",
                "context_note": "Tekanan ruang uap tangki turun di bawah tekanan atmosferik (< -5 mbar) saat pengosongan.",
                "causes": [
                    "Pompa keluar P-202 beroperasi cepat sementara suplai N₂ blanketing (PIC-201) gagal membuka",
                    "Pendinginan mendadak ruang uap (misal hujan deras setelah siang panas)",
                    "Sisi vakum PVRV-201 atau Flame Arrester FA-201 tersumbat",
                ],
                "cause_keywords": ["p-202", "pengosongan", "nitrogen", "n2", "pic-201", "hujan", "pendinginan", "pvrv", "sumbat"],
                "consequences": (
                    "Tangki atmosferik berdinding tipis tidak tahan terhadap tekanan vakum sehingga dinding atau atap tangki "
                    "akan penyok dan kolaps ke dalam (tank implosion / buckling). Kerusakan struktur dapat merobek sambungan las, "
                    "memicu kebocoran gasoline dan potensi kebakaran/ledakan."
                ),
                "consequence_keywords": ["vakum", "penyok", "kolaps", "implosion", "buckling", "robek", "bocor", "kebakaran"],
                "safeguards": [
                    "PIC-201 menyuplai gas N₂ saat tekanan turun di bawah 0.02 barg",
                    "Sisi vakum PVRV-201 membuka untuk memasukkan udara/gas mencegah vakum berlebih",
                ],
                "safeguard_keywords": ["pic", "n2", "nitrogen", "pvrv", "vacuum", "relief"],
                "recommendations": [
                    "Lakukan inspeksi rutin pada PVRV-201 dan Flame Arrester FA-201 terhadap korosi atau penyumbatan",
                    "Pasang Pressure Alarm Low (PAL-201) dengan interlock mematikan pompa keluar P-202 saat vakum terdeteksi",
                ],
                "recommendation_keywords": ["inspeksi", "pal", "alarm", "interlock", "p-202", "pvrv", "flame arrester"],
            },
            {
                "id": "tank_more_pressure",
                "guide_word": "More",
                "parameter": "Pressure",
                "deviation": "More Pressure (Tekanan Berlebih di Ruang Uap T-201)",
                "context_note": "Tekanan di dalam tangki T-201 naik melampaui batas desain +50 mbar.",
                "causes": [
                    "Regulator N₂ blanketing (PIC-201) gagal terbuka penuh (fail-open)",
                    "Pengisian cepat (pump-in) saat PVRV-201/FA-201 tersumbat",
                    "Pemanasan eksternal (paparan sinar matahari ekstrem atau kebakaran di sekitar tangki) yang menguapkan gasoline",
                ],
                "cause_keywords": ["pic-201", "n2", "nitrogen", "fail-open", "pvrv", "sumbat", "kebakaran", "eksternal", "pengisian"],
                "consequences": (
                    "Tangki T-201 mengalami overpressure dan sambungan lemah antara atap dan dinding (weak roof-to-shell seam) "
                    "dapat sobek atau tangki pecah, melepaskan uap gasoline dalam jumlah besar ke atmosfer yang berisiko terbakar dan meledak."
                ),
                "consequence_keywords": ["overpressure", "sobek", "pecah", "rupture", "uap", "kebakaran", "ledakan", "atap"],
                "safeguards": [
                    "PVRV-201 melepas tekanan berlebih melalui Flame Arrester FA-201",
                    "Desain weak roof-to-shell seam (frangible roof) sesuai API 650",
                ],
                "safeguard_keywords": ["pvrv", "flame arrester", "fa-201", "frangible", "relief"],
                "recommendations": [
                    "Pasang Emergency Venting tambahan (sesuai API 2000) untuk skenario kebakaran eksternal",
                    "Tambahkan Pressure Alarm High (PAH-201) di ruang kontrol dan restriction orifice pada suplai N₂",
                ],
                "recommendation_keywords": ["emergency vent", "api 2000", "pah", "alarm", "orifice", "n2"],
            },
            {
                "id": "tank_no_flow_n2",
                "guide_word": "No",
                "parameter": "Flow",
                "deviation": "No Flow (Aliran Nitrogen Blanketing ke T-201 Terhenti)",
                "context_note": "Suplai gas inert N₂ melalui PIC-201 terhenti total.",
                "causes": [
                    "Kegagalan suplai header Nitrogen pabrik atau valve isolasi N₂ tertutup",
                    "Regulator PIC-201 macet tertutup (fail-closed) atau tersumbat",
                ],
                "cause_keywords": ["header", "nitrogen", "n2", "valve", "tutup", "pic-201", "macet", "sumbat"],
                "consequences": (
                    "Saat level tangki turun, udara luar (mengandung O₂ 21%) terisap masuk melalui PVRV ke dalam ruang uap tangki, "
                    "membentuk campuran uap gasoline-udara yang berada dalam batas mudah terbakar (flammable range). "
                    "Percikan listrik statis atau petir dapat memicu ledakan internal tangki (internal tank explosion)."
                ),
                "consequence_keywords": ["udara", "oksigen", "o2", "flammable", "meledak", "ledakan", "internal", "statis"],
                "safeguards": [
                    "FA-201 (Flame Arrester) mencegah perambatan api dari luar masuk melalui vent",
                    "Grounding dan bonding tangki untuk meminimalkan listrik statis",
                ],
                "safeguard_keywords": ["flame arrester", "fa-201", "grounding", "bonding"],
                "recommendations": [
                    "Pasang Oxygen Analyzer (AI) atau Pressure Low Alarm (PAL) pada tangki untuk mendeteksi hilangnya N₂ blanketing",
                    "Sediakan cadangan suplai N₂ atau botol N₂ backup otomatis",
                ],
                "recommendation_keywords": ["oxygen", "o2", "analyzer", "pal", "alarm", "backup", "cadangan"],
            },
            {
                "id": "tank_more_temp",
                "guide_word": "More",
                "parameter": "Temperature",
                "deviation": "More Temperature (Suhu Tangki T-201 Naik Drastis)",
                "context_note": "Suhu cairan dan uap gasoline di T-201 meningkat jauh di atas 30 °C.",
                "causes": [
                    "Kebakaran di area bund atau tangki tetangga (external fire exposure)",
                    "Umpan gasoline masuk dari proses hulu masih bersuhu tinggi (kegagalan pendingin hulu)",
                ],
                "cause_keywords": ["kebakaran", "api", "eksternal", "umpan", "panas", "hulu", "pendingin"],
                "consequences": (
                    "Laju penguapan gasoline meningkat tajam menyebabkan tekanan uap berlebih, berisiko merusak struktur tangki "
                    "atau menyebabkan boilover/bleve-like rupture jika terpapar api berkepanjangan, memicu eskalasi kebakaran besar."
                ),
                "consequence_keywords": ["penguapan", "tekanan", "overpressure", "pecah", "kebakaran", "eskalasi", "ledakan"],
                "safeguards": [
                    "PVRV-201 membantu melepas uap berlebih",
                    "Bund wall membatasi penyebaran cairan jika terjadi kebocoran",
                ],
                "safeguard_keywords": ["pvrv", "bund", "dike", "relief"],
                "recommendations": [
                    "Pasang sistem Fire Water Deluge / Cooling Ring dan Foam Pourer pada tangki T-201",
                    "Pasang Temperature Indicator & Alarm High (TI/TAH) pada tangki serta emergency vent sesuai API 2000",
                ],
                "recommendation_keywords": ["deluge", "water spray", "foam", "tah", "temperature", "emergency vent"],
            },
            {
                "id": "tank_reverse_flow",
                "guide_word": "Reverse",
                "parameter": "Flow",
                "deviation": "Reverse Flow (Aliran Balik dari Jalur Distribusi ke T-201)",
                "context_note": "Cairan dari header distribusi mengalir balik melalui pompa P-202 masuk ke tangki T-201.",
                "causes": [
                    "Pompa P-202 trip saat tekanan header distribusi lebih tinggi dan check valve gagal menutup",
                    "Kesalahan pembukaan jalur transfer dari tangki lain yang bertekanan lebih tinggi",
                ],
                "cause_keywords": ["p-202", "pompa", "trip", "check valve", "header", "tekanan", "transfer"],
                "consequences": (
                    "Terjadi kontaminasi produk jika fluida berbeda atau pengisian balik tak terkendali yang menyebabkan "
                    "level tangki T-201 naik hingga overfill, tumpah, dan berisiko kebakaran/ledakan uap gasoline."
                ),
                "consequence_keywords": ["kontaminasi", "overfill", "meluap", "tumpah", "kebakaran", "ledakan"],
                "safeguards": [
                    "Check valve pada sisi discharge pompa P-202",
                    "LIC-201 dan LAH-201 memantau kenaikan level di tangki",
                ],
                "safeguard_keywords": ["check valve", "lic", "lah", "alarm"],
                "recommendations": [
                    "Pastikan pemasangan check valve terawat baik atau tambahkan motorized isolation valve (MOV) yang menutup otomatis saat P-202 mati",
                ],
                "recommendation_keywords": ["mov", "isolation valve", "check valve", "otomatis", "interlock"],
            },
        ],
    },
    "heat_exchanger": {
        "name": "Shell-and-Tube Heat Exchanger (E-301)",
        "short_name": "Heat Exchanger",
        "category": "Penukar Panas Proses Hidrokarbon",
        "description": (
            "Penukar panas tipe Shell-and-Tube (E-301) yang berfungsi mendinginkan aliran hidrokarbon cair "
            "panas dari reaktor sebelum masuk ke tangki penyimpanan. Fluida proses hidrokarbon mengalir di sisi "
            "Tube (tekanan tinggi 8.0 barg, masuk 140 °C -> keluar 45 °C), sedangkan Cooling Water (CW) mengalir di sisi "
            "Shell (tekanan rendah 3.5 barg, masuk 30 °C -> keluar 42 °C). Suhu keluar proses dikontrol oleh TIC-301."
        ),
        "normal_parameters": {
            "Suhu Tube-side (Proses)": "In: 140 °C | Out: 45 °C",
            "Tekanan Tube-side": "8.0 barg (Desain: 12 barg)",
            "Aliran Tube-side": "8.000 kg/jam (Hidrokarbon)",
            "Suhu Shell-side (CW)": "In: 30 °C | Out: 42 °C",
            "Tekanan Shell-side": "3.5 barg (Desain: 6.0 barg)",
            "Aliran Cooling Water": "15.000 kg/jam (FIC-301)",
        },
        "existing_system_safeguards": [
            "TIC-301 & TV-301 (Kontrol suhu outlet hidrokarbon dengan mengatur aliran CW)",
            "TAH-301 (Alarm suhu tinggi outlet hidrokarbon @ 60 °C)",
            "PSV-301 (Pressure Safety Valve pada sisi Shell @ 5.5 barg untuk antisipasi ekspansi termal / tube rupture)",
            "PI-301 & PI-302 (Indikator tekanan pada sisi Tube dan Shell)",
        ],
        "svg_diagram": """
<svg viewBox="0 0 760 390" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff;border-radius:10px;border:1px solid #dce3ea;font-family:Arial,sans-serif;">
  <defs>
    <marker id="arrow3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b"/>
    </marker>
    <marker id="arrow3-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0284c7"/>
    </marker>
  </defs>

  <text x="20" y="26" font-size="14" font-weight="bold" fill="#0f172a">P&amp;ID Skematik: Shell-and-Tube Heat Exchanger (E-301)</text>

  <!-- Tube Side Inlet (Process Hot) -->
  <line x1="30" y1="195" x2="215" y2="195" stroke="#dc2626" stroke-width="3" marker-end="url(#arrow3)"/>
  <text x="30" y="180" font-size="11" font-weight="bold" fill="#dc2626">Hidrokarbon Masuk (Tube)</text>
  <text x="30" y="214" font-size="10" fill="#64748b">140 °C | 8.0 barg | 8.000 kg/jam</text>

  <!-- Exchanger Shell E-301 -->
  <rect x="220" y="140" width="280" height="110" rx="22" fill="#e0f2fe" stroke="#0f172a" stroke-width="2.5"/>
  <!-- Tubes inside -->
  <line x1="220" y1="172" x2="500" y2="172" stroke="#b91c1c" stroke-width="2"/>
  <line x1="220" y1="195" x2="500" y2="195" stroke="#b91c1c" stroke-width="2"/>
  <line x1="220" y1="218" x2="500" y2="218" stroke="#b91c1c" stroke-width="2"/>
  <rect x="305" y="177" width="110" height="36" rx="6" fill="#ffffff" opacity="0.9"/>
  <text x="360" y="194" font-size="13" font-weight="bold" text-anchor="middle" fill="#0f172a">E-301</text>
  <text x="360" y="207" font-size="9" text-anchor="middle" fill="#475569">Shell: 3.5 barg | Tube: 8.0 barg</text>

  <!-- Tube Side Outlet (Process Cooled) -->
  <line x1="500" y1="195" x2="710" y2="195" stroke="#ea580c" stroke-width="3" marker-end="url(#arrow3)"/>
  <text x="530" y="180" font-size="11" font-weight="bold" fill="#ea580c">Hidrokarbon Keluar (45 °C)</text>
  <text x="530" y="214" font-size="10" fill="#64748b">Menuju Tangki Penyimpanan</text>

  <!-- TIC-301 / TAH-301 -->
  <circle cx="575" cy="125" r="18" fill="#fef2f2" stroke="#dc2626" stroke-width="1.8"/>
  <text x="575" y="122" font-size="8" font-weight="bold" text-anchor="middle" fill="#dc2626">TIC/TAH</text>
  <text x="575" y="133" font-size="8" text-anchor="middle" fill="#dc2626">301</text>
  <line x1="575" y1="143" x2="575" y2="195" stroke="#dc2626" stroke-width="1.3" stroke-dasharray="3,2"/>

  <!-- Cooling Water Inlet (Shell Bottom) -->
  <polyline points="270,335 270,250" fill="none" stroke="#0284c7" stroke-width="2.5" marker-end="url(#arrow3-blue)"/>
  <text x="120" y="340" font-size="11" font-weight="bold" fill="#0284c7">CW Supply (30 °C | 3.5 barg)</text>
  <text x="120" y="355" font-size="10" fill="#64748b">15.000 kg/jam</text>
  <!-- TV-301 -->
  <polygon points="262,285 270,295 278,285" fill="#fff" stroke="#0284c7" stroke-width="1.5"/>
  <polygon points="262,305 270,295 278,305" fill="#fff" stroke="#0284c7" stroke-width="1.5"/>
  <text x="284" y="299" font-size="9" font-weight="bold" fill="#0284c7">TV-301</text>
  <polyline points="575,107 575,80 390,80 390,295 278,295" fill="none" stroke="#0284c7" stroke-width="1.1" stroke-dasharray="3,2"/>

  <!-- Cooling Water Outlet (Shell Top) -->
  <polyline points="450,140 450,65 550,65" fill="none" stroke="#0284c7" stroke-width="2.5" marker-end="url(#arrow3-blue)"/>
  <text x="558" y="69" font-size="11" font-weight="bold" fill="#0284c7">CW Return (42 °C)</text>

  <!-- PSV-301 on Shell -->
  <polyline points="270,140 270,65 200,65" fill="none" stroke="#dc2626" stroke-width="2" marker-end="url(#arrow3)"/>
  <circle cx="270" cy="98" r="11" fill="#fee2e2" stroke="#dc2626" stroke-width="1.8"/>
  <text x="270" y="101" font-size="7.5" font-weight="bold" text-anchor="middle" fill="#dc2626">PSV</text>
  <text x="80" y="69" font-size="10" font-weight="bold" fill="#dc2626">PSV-301 (5.5 barg)</text>
</svg>
""",
        "scenarios": [
            {
                "id": "he_no_flow_cw",
                "guide_word": "No",
                "parameter": "Flow",
                "deviation": "No Flow (Aliran Cooling Water pada Shell-side E-301 Terhenti)",
                "context_note": "Aliran Cooling Water (15.000 kg/jam) berhenti total sementara hidrokarbon 140 °C terus mengalir.",
                "causes": [
                    "Pompa sirkulasi Cooling Water trip / mati",
                    "Control valve TV-301 gagal menutup (fail-closed) atau katup isolasi CW tertutup",
                    "Penyumbatan total pada saluran masuk Cooling Water",
                ],
                "cause_keywords": ["pompa", "trip", "tv-301", "tutup", "fail-closed", "sumbat", "cooling"],
                "consequences": (
                    "Hidrokarbon tidak terdinginkan dan keluar pada suhu 140 °C menuju tangki penyimpanan hilir, "
                    "menyebabkan penguapan hidrokarbon di tangki penyimpanan, overpressure tangki, dan potensi kebakaran/ledakan. "
                    "Selain itu, air yang terperangkap di sisi shell dapat mendidih (thermal expansion) dan menyebabkan overpressure pada shell."
                ),
                "consequence_keywords": ["suhu naik", "panas", "140", "tangki", "menguap", "overpressure", "mendidih", "kebakaran", "ledakan"],
                "safeguards": [
                    "TAH-301 membunyikan alarm suhu tinggi (@ 60 °C) di ruang kontrol",
                    "PSV-301 melindungi sisi shell dari overpressure akibat ekspansi termal / pendidihan air",
                ],
                "safeguard_keywords": ["tah", "alarm", "psv", "operator", "relief"],
                "recommendations": [
                    "Pasang Temperature Alarm High-High (TAHH-301) yang terhubung dengan interlock untuk menghentikan aliran proses hulu",
                    "Gunakan control valve TV-301 tipe Fail-Open (FO) pada kehilangan udara instrumen",
                ],
                "recommendation_keywords": ["tahh", "interlock", "fail-open", "shutoff", "flow switch", "fal"],
            },
            {
                "id": "he_more_pressure_shell",
                "guide_word": "More",
                "parameter": "Pressure",
                "deviation": "More Pressure (Tekanan Berlebih pada Shell-side akibat Tube Rupture)",
                "context_note": "Tekanan di sisi shell (desain 6.0 barg) melonjak mendekati tekanan sisi tube (8.0 barg).",
                "causes": [
                    "Pecahnya pipa penukar panas (Tube Rupture) akibat korosi, erosi, atau kelelahan termal sehingga hidrokarbon 8.0 barg masuk ke shell 3.5 barg",
                    "Ekspansi termal cairan terperangkap di sisi shell saat valve isolasi tertutup dan tube masih panas",
                ],
                "cause_keywords": ["tube rupture", "pecah", "bocor", "korosi", "ekspansi", "terperangkap", "8.0"],
                "consequences": (
                    "Sisi shell E-301 (desain 6.0 barg) terekspos tekanan 8.0 barg sehingga mengalami overpressure dan berpotensi "
                    "pecah (shell rupture). Hidrokarbon juga masuk ke jaringan Cooling Water Return menuju Cooling Tower, "
                    "membentuk awan uap mudah terbakar di area utilitas yang berisiko kebakaran/ledakan besar."
                ),
                "consequence_keywords": ["overpressure", "pecah", "rupture", "kontaminasi", "cooling tower", "uap", "kebakaran", "ledakan"],
                "safeguards": [
                    "PSV-301 pada sisi shell (@ 5.5 barg) melepas tekanan berlebih ke flare/safe location",
                    "PI-301 dan PI-302 memungkinkan operator memantau anomali tekanan",
                ],
                "safeguard_keywords": ["psv", "pi-301", "pi-302", "relief", "flare"],
                "recommendations": [
                    "Pasang Hydrocarbon / Gas Detector pada jalur Cooling Water Return untuk mendeteksi kebocoran tube lebih dini",
                    "Pastikan kapasitas PSV-301 memadai untuk skenario full tube rupture (sesuai API 521)",
                    "Lakukan inspeksi ketebalan tube (Eddy Current Testing) secara berkala",
                ],
                "recommendation_keywords": ["gas detector", "hydrocarbon", "api 521", "psv", "eddy current", "inspeksi"],
            },
            {
                "id": "he_less_flow_cw",
                "guide_word": "Less",
                "parameter": "Flow",
                "deviation": "Less Flow (Aliran Cooling Water Berkurang)",
                "context_note": "Laju alir Cooling Water turun di bawah 15.000 kg/jam saat beban panas proses tetap.",
                "causes": [
                    "Fouling atau kerak di dalam shell E-301 meningkatkan pressure drop",
                    "Katup TV-301 terbuka sebagian karena malfungsi TIC-301 atau kebocoran pada header CW",
                ],
                "cause_keywords": ["fouling", "kerak", "tv-301", "tic-301", "bocor", "sumbat", "sebagian"],
                "consequences": (
                    "Suhu outlet hidrokarbon meningkat di atas 45 °C, menurunkan kualitas produk/keselamatan penyimpanan hilir "
                    "(penguapan berlebih di tangki penyimpanan), serta mempercepat fouling dan korosi lokal pada sisi shell akibat suhu air terlalu tinggi."
                ),
                "consequence_keywords": ["suhu naik", "outlet", "45", "penguapan", "tangki", "fouling", "korosi"],
                "safeguards": [
                    "TIC-301 mencoba membuka TV-301 lebih lebar untuk mengkompensasi kenaikan suhu",
                    "TAH-301 memberikan alarm suhu tinggi pada outlet hidrokarbon",
                ],
                "safeguard_keywords": ["tic", "tv-301", "tah", "alarm"],
                "recommendations": [
                    "Tambahkan Flow Alarm Low (FAL-301) pada jalur Cooling Water dan jadwal pembersihan (cleaning) berkala",
                ],
                "recommendation_keywords": ["fal", "flow alarm", "cleaning", "pembersihan", "differential pressure"],
            },
            {
                "id": "he_more_temp",
                "guide_word": "More",
                "parameter": "Temperature",
                "deviation": "More Temperature (Suhu Outlet Hidrokarbon Melebihi 45 °C)",
                "context_note": "Suhu hidrokarbon yang keluar dari E-301 menuju tangki penyimpanan naik signifikan.",
                "causes": [
                    "Suhu inlet hidrokarbon dari reaktor lebih tinggi dari desain (> 140 °C)",
                    "Aliran Cooling Water tidak mencukupi atau suhu CW supply naik (gangguan Cooling Tower)",
                    "Fouling berat pada permukaan tube sehingga koefisien perpindahan panas turun",
                ],
                "cause_keywords": ["inlet", "reaktor", "cooling", "tower", "fouling", "cw"],
                "consequences": (
                    "Hidrokarbon bersuhu tinggi masuk ke tangki penyimpanan atmosferik menyebabkan penguapan cepat (flashing), "
                    "peningkatan tekanan ruang uap tangki, pelepasan VOC ke atmosfer, dan risiko kebakaran/ledakan di area tangki."
                ),
                "consequence_keywords": ["penguapan", "flashing", "tangki", "overpressure", "voc", "kebakaran", "ledakan"],
                "safeguards": [
                    "TIC-301 membuka penuh TV-301 untuk memaksimalkan aliran air pendingin",
                    "TAH-301 memperingatkan operator saat suhu mencapai 60 °C",
                ],
                "safeguard_keywords": ["tic", "tv-301", "tah", "alarm"],
                "recommendations": [
                    "Pasang TAHH-301 dengan interlock bypass/shutoff untuk mengalihkan atau menghentikan aliran ke tangki penyimpanan",
                ],
                "recommendation_keywords": ["tahh", "interlock", "shutoff", "divert", "tangki"],
            },
            {
                "id": "he_more_flow_process",
                "guide_word": "More",
                "parameter": "Flow",
                "deviation": "More Flow (Aliran Hidrokarbon Melebihi Kapasitas Desain)",
                "context_note": "Laju alir fluida proses pada sisi tube melebihi 8.000 kg/jam.",
                "causes": [
                    "Control valve hulu gagal terbuka penuh atau gangguan kontrol laju alir reaktor",
                    "Tekanan sistem hulu meningkat drastis",
                ],
                "cause_keywords": ["valve", "hulu", "kontrol", "tekanan", "reaktor"],
                "consequences": (
                    "Beban panas melebihi kapasitas desain E-301 sehingga suhu outlet hidrokarbon naik; selain itu kecepatan aliran tinggi "
                    "menyebabkan erosi-korosi pada tube dan getaran mekanis (flow-induced vibration) yang berujung pada kebocoran tube."
                ),
                "consequence_keywords": ["suhu naik", "kapasitas", "erosi", "getaran", "vibration", "bocor", "tube"],
                "safeguards": [
                    "TIC-301 meningkatkan aliran Cooling Water hingga kapasitas maksimum TV-301",
                    "TAH-301 memberi alarm jika suhu outlet melebihi 60 °C",
                ],
                "safeguard_keywords": ["tic", "tv-301", "tah", "alarm"],
                "recommendations": [
                    "Pasang Flow Alarm High (FAH) pada aliran umpan ke E-301 dan periksa batas kecepatan fluida desain (API 660/TEMA)",
                ],
                "recommendation_keywords": ["fah", "flow alarm", "tema", "api 660", "batas"],
            },
            {
                "id": "he_reverse_flow",
                "guide_word": "Reverse",
                "parameter": "Flow",
                "deviation": "Reverse Flow (Aliran Balik Hidrokarbon dari Hilir ke E-301)",
                "context_note": "Fluida dari sisi outlet / tangki bertekanan mengalir balik melewati tube E-301 menuju hulu.",
                "causes": [
                    "Pompa umpan hulu trip sehingga tekanan di sisi hulu turun di bawah tekanan sistem hilir",
                    "Check valve pada jalur proses tidak berfungsi atau tidak terpasang",
                ],
                "cause_keywords": ["pompa", "trip", "tekanan", "check valve", "hulu"],
                "consequences": (
                    "Terjadi aliran balik fluida dingin/produk ke unit hulu yang bersuhu tinggi, menyebabkan thermal shock pada peralatan hulu, "
                    "kontaminasi proses, dan potensi gangguan operasi atau kebocoran flange akibat perubahan suhu mendadak."
                ),
                "consequence_keywords": ["thermal shock", "kontaminasi", "bocor", "flange", "kerusakan", "gangguan"],
                "safeguards": [
                    "PI-301/PI-302 membantu operator mengidentifikasi penurunan tekanan hulu",
                ],
                "safeguard_keywords": ["pi-301", "pi-302", "operator"],
                "recommendations": [
                    "Pasang check valve (non-return valve) pada sisi outlet E-301 atau di hilir pompa umpan",
                ],
                "recommendation_keywords": ["check valve", "non-return", "isolasi"],
            },
        ],
    },
}
