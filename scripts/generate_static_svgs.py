"""
Generate rich, GitHub-safe animated SVGs (CSS @keyframes + SMIL animations)
for SakshamSharma1211/SakshamSharma1211 profile README.
"""

import os

ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
os.makedirs(ASSETS, exist_ok=True)


def write_svg(name: str, content: str):
    path = os.path.join(ASSETS, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Generated {name}")


def build_hero_banner():
    svg = """
<svg width="900" height="290" viewBox="0 0 900 290" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="900" y2="290" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#05050a"/>
      <stop offset="55%" stop-color="#090c18"/>
      <stop offset="100%" stop-color="#11091f"/>
    </linearGradient>
    <linearGradient id="neonLine" x1="0" y1="0" x2="900" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#00f0ff"/>
      <stop offset="50%" stop-color="#a855f7"/>
      <stop offset="100%" stop-color="#ec4899"/>
    </linearGradient>
    <linearGradient id="nameGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff">
        <animate attributeName="stop-color" values="#ffffff;#00f0ff;#ffffff" dur="5s" repeatCount="indefinite"/>
      </stop>
      <stop offset="55%" stop-color="#00f0ff">
        <animate attributeName="stop-color" values="#00f0ff;#a855f7;#00f0ff" dur="5s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="#a855f7">
        <animate attributeName="stop-color" values="#a855f7;#ec4899;#a855f7" dur="5s" repeatCount="indefinite"/>
      </stop>
    </linearGradient>
    <radialGradient id="glowCyan" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#00f0ff" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#00f0ff" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowViolet" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#a855f7" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#a855f7" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="cardClip">
      <rect x="2" y="2" width="896" height="286" rx="22"/>
    </clipPath>
    <style>
      .title { font-family: system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif; font-weight: 800; font-size: 56px; letter-spacing: -1px; }
      .mono { font-family: ui-monospace, 'Cascadia Code', Consolas, monospace; }
      .sans { font-family: system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif; }
      @keyframes role1 { 0%, 22% { opacity: 1; transform: translateY(0); } 25%, 97% { opacity: 0; transform: translateY(-10px); } 100% { opacity: 1; transform: translateY(0); } }
      @keyframes role2 { 0%, 22% { opacity: 0; transform: translateY(10px); } 25%, 47% { opacity: 1; transform: translateY(0); } 50%, 100% { opacity: 0; transform: translateY(-10px); } }
      @keyframes role3 { 0%, 47% { opacity: 0; transform: translateY(10px); } 50%, 72% { opacity: 1; transform: translateY(0); } 75%, 100% { opacity: 0; transform: translateY(-10px); } }
      @keyframes role4 { 0%, 72% { opacity: 0; transform: translateY(10px); } 75%, 97% { opacity: 1; transform: translateY(0); } 100% { opacity: 0; transform: translateY(-10px); } }
      .r1 { animation: role1 12s infinite ease-in-out; }
      .r2 { animation: role2 12s infinite ease-in-out; }
      .r3 { animation: role3 12s infinite ease-in-out; }
      .r4 { animation: role4 12s infinite ease-in-out; }
      @keyframes blink { 0%, 49% { opacity: 1; } 50%, 100% { opacity: 0; } }
      .cursor { animation: blink 1s infinite; }
    </style>
  </defs>

  <g clip-path="url(#cardClip)">
    <rect width="900" height="290" fill="url(#bgGrad)"/>

    <!-- Ambient glows -->
    <circle cx="150" cy="70" r="190" fill="url(#glowCyan)">
      <animate attributeName="cx" values="140;220;140" dur="9s" repeatCount="indefinite"/>
    </circle>
    <circle cx="760" cy="210" r="210" fill="url(#glowViolet)">
      <animate attributeName="cy" values="210;150;210" dur="10s" repeatCount="indefinite"/>
    </circle>

    <!-- Subtle perspective grid -->
    <g stroke="#94a3b8" stroke-opacity="0.06" stroke-width="1">
      <line x1="0" y1="60" x2="900" y2="60"/>
      <line x1="0" y1="120" x2="900" y2="120"/>
      <line x1="0" y1="180" x2="900" y2="180"/>
      <line x1="0" y1="240" x2="900" y2="240"/>
      <line x1="150" y1="0" x2="150" y2="290"/>
      <line x1="300" y1="0" x2="300" y2="290"/>
      <line x1="450" y1="0" x2="450" y2="290"/>
      <line x1="600" y1="0" x2="600" y2="290"/>
      <line x1="750" y1="0" x2="750" y2="290"/>
    </g>

    <!-- Right-side animated neural orbital core -->
    <g transform="translate(755, 132)">
      <circle r="76" stroke="#00f0ff" stroke-opacity="0.25" stroke-width="1.2" stroke-dasharray="6 8">
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="18s" repeatCount="indefinite"/>
      </circle>
      <circle r="54" stroke="#a855f7" stroke-opacity="0.4" stroke-width="1.5" stroke-dasharray="14 6">
        <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="12s" repeatCount="indefinite"/>
      </circle>
      <circle r="32" stroke="#ec4899" stroke-opacity="0.45" stroke-width="1.2" stroke-dasharray="4 6">
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="8s" repeatCount="indefinite"/>
      </circle>
      <!-- Orbiting AI nodes -->
      <g>
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="14s" repeatCount="indefinite"/>
        <circle cx="76" cy="0" r="4.5" fill="#00f0ff"/>
        <circle cx="-76" cy="0" r="3.5" fill="#ec4899"/>
      </g>
      <g>
        <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="10s" repeatCount="indefinite"/>
        <circle cx="0" cy="-54" r="4" fill="#a855f7"/>
        <circle cx="0" cy="54" r="3.5" fill="#34d399"/>
      </g>
      <circle r="10" fill="#00f0ff" fill-opacity="0.2">
        <animate attributeName="r" values="8;15;8" dur="2.8s" repeatCount="indefinite"/>
      </circle>
      <circle r="4.5" fill="#ffffff"/>
      <text x="0" y="102" text-anchor="middle" fill="#94a3b8" font-size="10" class="mono">AGENTIC AI · ML</text>
    </g>

    <!-- Neural traveling pulse line -->
    <path id="pulsePath" d="M 48 44 L 320 44 L 350 64 L 620 64" stroke="#00f0ff" stroke-opacity="0.25" stroke-width="1.2" fill="none"/>
    <circle r="3" fill="#00f0ff">
      <animateMotion dur="3.6s" repeatCount="indefinite">
        <mpath href="#pulsePath"/>
      </animateMotion>
    </circle>

    <!-- Top status badge -->
    <g transform="translate(48, 36)">
      <rect width="248" height="26" rx="13" fill="#0b1322" stroke="#00f0ff" stroke-opacity="0.4"/>
      <circle cx="16" cy="13" r="4" fill="#34d399">
        <animate attributeName="opacity" values="1;0.3;1" dur="1.6s" repeatCount="indefinite"/>
      </circle>
      <text x="28" y="17" fill="#cbd5e1" font-size="11" class="mono">OPEN FOR AI / ML ROLES</text>
    </g>

    <!-- Mixed-case interactive hero name -->
    <text x="48" y="132" fill="url(#nameGrad)" class="title">Saksham Sharma</text>

    <!-- Animated rotating role carousel -->
    <g transform="translate(48, 174)">
      <text x="0" y="0" fill="#00f0ff" font-size="20" font-weight="600" class="mono r1">&gt; AI &amp; Agentic Systems Engineer</text>
      <text x="0" y="0" fill="#c084fc" font-size="20" font-weight="600" class="mono r2">&gt; Creator of Masa · 13-Mode Study Twin</text>
      <text x="0" y="0" fill="#34d399" font-size="20" font-weight="600" class="mono r3">&gt; V-Assistant · 20 Gemini Function Tools</text>
      <text x="0" y="0" fill="#fbbf24" font-size="20" font-weight="600" class="mono r4">&gt; BCA Data Science &amp; AI · Jaipur, IN</text>
      <rect x="526" y="-17" width="10" height="21" rx="2" fill="#00f0ff" class="cursor"/>
    </g>

    <!-- Concise human subtitle -->
    <text x="48" y="216" fill="#94a3b8" font-size="14" class="sans">
      I build AI agents, voice systems, computer vision apps &amp; ML pipelines you can actually run live.
    </text>

    <!-- Flowing bottom wave -->
    <path fill="#00f0ff" fill-opacity="0.11">
      <animate attributeName="d" dur="7s" repeatCount="indefinite"
        values="M0 258 Q 225 236 450 258 T 900 258 L 900 290 L 0 290 Z;
                M0 258 Q 225 278 450 252 T 900 258 L 900 290 L 0 290 Z;
                M0 258 Q 225 236 450 258 T 900 258 L 900 290 L 0 290 Z"/>
    </path>
    <path fill="#a855f7" fill-opacity="0.12">
      <animate attributeName="d" dur="5.5s" repeatCount="indefinite"
        values="M0 268 Q 240 284 480 264 T 900 268 L 900 290 L 0 290 Z;
                M0 268 Q 240 248 480 272 T 900 264 L 900 290 L 0 290 Z;
                M0 268 Q 240 284 480 264 T 900 268 L 900 290 L 0 290 Z"/>
    </path>
  </g>

  <rect x="1.5" y="1.5" width="897" height="287" rx="22" stroke="url(#neonLine)" stroke-opacity="0.55" stroke-width="1.5"/>
</svg>
"""
    write_svg("hero-banner.svg", svg)


def build_terminal_hud():
    svg = """
<svg width="900" height="230" viewBox="0 0 900 230" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="termBorder" x1="0" y1="0" x2="900" y2="230" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#00f0ff" stop-opacity="0.45"/>
      <stop offset="50%" stop-color="#a855f7" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#ec4899" stop-opacity="0.45"/>
    </linearGradient>
    <linearGradient id="scanGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#00f0ff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#00f0ff" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#00f0ff" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="termClip">
      <rect x="1" y="1" width="898" height="228" rx="18"/>
    </clipPath>
    <style>
      .mono { font-family: ui-monospace, 'Cascadia Code', Consolas, monospace; font-size: 13px; }
      @keyframes revealLine1 { 0% { opacity: 0; } 12%, 100% { opacity: 1; } }
      @keyframes revealLine2 { 0%, 16% { opacity: 0; } 28%, 100% { opacity: 1; } }
      @keyframes revealLine3 { 0%, 34% { opacity: 0; } 46%, 100% { opacity: 1; } }
      @keyframes revealLine4 { 0%, 52% { opacity: 0; } 64%, 100% { opacity: 1; } }
      @keyframes pulseCursor { 0%, 49% { opacity: 1; } 50%, 100% { opacity: 0; } }
      .l1 { animation: revealLine1 8s infinite; }
      .l2 { animation: revealLine2 8s infinite; }
      .l3 { animation: revealLine3 8s infinite; }
      .l4 { animation: revealLine4 8s infinite; }
      .cur { animation: pulseCursor 0.9s infinite; }
    </style>
  </defs>

  <g clip-path="url(#termClip)">
    <rect width="900" height="230" fill="#070911"/>

    <!-- Window chrome -->
    <rect width="900" height="34" fill="#0d111e"/>
    <circle cx="22" cy="17" r="5.5" fill="#fb7185"/>
    <circle cx="42" cy="17" r="5.5" fill="#fbbf24"/>
    <circle cx="62" cy="17" r="5.5" fill="#34d399"/>
    <text x="450" y="21" text-anchor="middle" fill="#64748b" font-size="11.5" class="mono">saksham@jaipur-ai-lab:~/workspace</text>

    <!-- Moving scanline -->
    <rect x="0" y="34" width="900" height="28" fill="url(#scanGrad)">
      <animate attributeName="y" values="34;210;34" dur="5.5s" repeatCount="indefinite"/>
    </rect>

    <!-- Terminal lines -->
    <g transform="translate(26, 66)">
      <text x="0" y="0" class="mono l1">
        <tspan fill="#34d399">$</tspan>
        <tspan fill="#e2e8f0"> whoami</tspan>
        <tspan fill="#64748b">  //  </tspan>
        <tspan fill="#00f0ff">Saksham Sharma · BCA Data Science &amp; AI (Poornima Univ)</tspan>
      </text>

      <text x="0" y="34" class="mono l2">
        <tspan fill="#34d399">$</tspan>
        <tspan fill="#e2e8f0"> cat stack.json</tspan>
        <tspan fill="#64748b">  -&gt;  </tspan>
        <tspan fill="#c084fc">["Python", "Gemini 2.5", "FastAPI", "pgvector", "Scikit-learn", "OpenCV"]</tspan>
      </text>

      <text x="0" y="68" class="mono l3">
        <tspan fill="#34d399">$</tspan>
        <tspan fill="#e2e8f0"> ls shipped/</tspan>
        <tspan fill="#64748b">  -&gt;  </tspan>
        <tspan fill="#fbbf24">Masa/  V-Assistant/  CineGen/  AirCanvas/  FakeJob-SVM/</tspan>
      </text>

      <text x="0" y="102" class="mono l4">
        <tspan fill="#34d399">$</tspan>
        <tspan fill="#e2e8f0"> ./proof</tspan>
        <tspan fill="#64748b">  -&gt;  </tspan>
        <tspan fill="#34d399">0.988 ROC-AUC (SVM) · 20 Gemini Tools · 15 Certs (90% IIT NPTEL)</tspan>
      </text>

      <text x="0" y="136" class="mono">
        <tspan fill="#34d399">$</tspan>
        <tspan fill="#94a3b8"> ready to build...</tspan>
      </text>
      <rect x="166" y="123" width="9" height="16" rx="2" fill="#00f0ff" class="cur"/>
    </g>
  </g>

  <rect x="1" y="1" width="898" height="228" rx="18" stroke="url(#termBorder)" stroke-width="1.4"/>
</svg>
"""
    write_svg("terminal-radar.svg", svg)


def build_project_cards():
    cards = [
        {
            "file": "proj-masa.svg",
            "title": "Masa AI — Study Twin",
            "badge": "LIVE APP",
            "badge_col": "#34d399",
            "accent": "#00f0ff",
            "line1": "13 Modes · pgvector Memory · BKT ML",
            "line2": "Prayogam Project Exhibition Finalist",
            "bar_w": 360,
        },
        {
            "file": "proj-vassitant.svg",
            "title": "V-Assistant (Anhoni)",
            "badge": "20 TOOLS",
            "badge_col": "#00f0ff",
            "accent": "#a855f7",
            "line1": "Gemini Function Calling · Local RAG",
            "line2": "Screen Vision · Offline Whisper + 3D HUD",
            "bar_w": 340,
        },
        {
            "file": "proj-aircanvas.svg",
            "title": "AirCanvas &amp; Gesture",
            "badge": "VISION",
            "badge_col": "#a855f7",
            "accent": "#38bdf8",
            "line1": "MediaPipe 21 Landmarks · WebSockets",
            "line2": "Real-Time Draw / Erase / Air Mouse",
            "bar_w": 325,
        },
        {
            "file": "proj-ml.svg",
            "title": "3Skill ML &amp; CineGen",
            "badge": "0.988 AUC",
            "badge_col": "#fbbf24",
            "accent": "#ec4899",
            "line1": "17,880-Row Fake Job SVM Classifier",
            "line2": "5-Stage FFmpeg AI Video Pipeline",
            "bar_w": 375,
        },
    ]

    for idx, c in enumerate(cards):
        svg = f"""
<svg width="430" height="155" viewBox="0 0 430 155" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="g{idx}" x1="0" y1="0" x2="430" y2="155" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#070a14"/>
      <stop offset="100%" stop-color="#0f0b1d"/>
    </linearGradient>
    <style>
      .t {{ font-family: system-ui, -apple-system, 'Segoe UI', sans-serif; font-weight: 700; font-size: 20px; }}
      .s {{ font-family: system-ui, -apple-system, 'Segoe UI', sans-serif; font-size: 13px; }}
      .m {{ font-family: ui-monospace, Consolas, monospace; font-size: 10.5px; font-weight: 600; }}
    </style>
  </defs>

  <rect x="1" y="1" width="428" height="153" rx="16" fill="url(#g{idx})" stroke="{c['accent']}" stroke-opacity="0.4" stroke-width="1.3"/>

  <!-- Subtle top glow -->
  <ellipse cx="360" cy="24" rx="90" ry="38" fill="{c['accent']}" fill-opacity="0.1"/>

  <!-- Badge -->
  <rect x="20" y="18" width="90" height="22" rx="11" fill="{c['badge_col']}" fill-opacity="0.14" stroke="{c['badge_col']}" stroke-opacity="0.45"/>
  <circle cx="32" cy="29" r="3.5" fill="{c['badge_col']}">
    <animate attributeName="opacity" values="1;0.25;1" dur="1.8s" repeatCount="indefinite"/>
  </circle>
  <text x="42" y="33" fill="{c['badge_col']}" class="m">{c['badge']}</text>

  <!-- Title & details -->
  <text x="20" y="66" fill="#ffffff" class="t">{c['title']}</text>
  <text x="20" y="90" fill="#cbd5e1" class="s">{c['line1']}</text>
  <text x="20" y="110" fill="#94a3b8" class="s">{c['line2']}</text>

  <!-- Animated progress accent bar -->
  <rect x="20" y="129" width="390" height="5" rx="2.5" fill="#1e293b"/>
  <rect x="20" y="129" width="{c['bar_w']}" height="5" rx="2.5" fill="{c['accent']}">
    <animate attributeName="width" values="60;{c['bar_w']};{c['bar_w'] - 25};{c['bar_w']}" dur="4.5s" repeatCount="indefinite"/>
  </rect>
</svg>
"""
        write_svg(c["file"], svg)


def build_footer_wave():
    svg = """
<svg width="900" height="115" viewBox="0 0 900 115" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="waveGrad" x1="0" y1="0" x2="900" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#00f0ff" stop-opacity="0.35"/>
      <stop offset="50%" stop-color="#a855f7" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#ec4899" stop-opacity="0.35"/>
    </linearGradient>
    <clipPath id="footClip">
      <rect width="900" height="115" rx="18"/>
    </clipPath>
    <style>
      .f { font-family: system-ui, -apple-system, 'Segoe UI', sans-serif; font-size: 13px; font-weight: 600; }
    </style>
  </defs>
  <g clip-path="url(#footClip)">
    <rect width="900" height="115" fill="#05050a"/>
    <path fill="url(#waveGrad)">
      <animate attributeName="d" dur="6.5s" repeatCount="indefinite"
        values="M0 55 Q 225 18 450 55 T 900 55 L 900 115 L 0 115 Z;
                M0 55 Q 225 88 450 48 T 900 58 L 900 115 L 0 115 Z;
                M0 55 Q 225 18 450 55 T 900 55 L 900 115 L 0 115 Z"/>
    </path>
    <text x="450" y="92" text-anchor="middle" fill="#e2e8f0" class="f">
      Crafted by Saksham Sharma · Jaipur, India · Always building something real
    </text>
  </g>
</svg>
"""
    write_svg("footer-wave.svg", svg)


if __name__ == "__main__":
    build_hero_banner()
    build_terminal_hud()
    build_project_cards()
    build_footer_wave()
