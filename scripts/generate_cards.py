import io
import json
import os
import urllib.request
from datetime import datetime, timedelta, timezone
from PIL import Image, ImageEnhance, ImageOps

USERNAME = os.environ.get("GITHUB_REPOSITORY_OWNER", "abhidev-sys")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
os.makedirs("assets", exist_ok=True)


def fetch_github_contributions(username: str, token: str):
    """Fetch last 12 months of contribution data via GitHub GraphQL API."""
    if not token:
        return None

    query = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                contributionCount
                date
                weekday
              }
            }
          }
        }
      }
    }
    """
    payload = json.dumps({"query": query, "variables": {"login": username}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "github-profile-bento-generator",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    except Exception as e:
        print(f"GraphQL fetch warning: {e}")
        return None


def compute_stats(calendar):
    """Compute streaks, active days, busiest day, and monthly totals."""
    today = datetime.now(timezone.utc).date()
    if not calendar:
        weeks = []
        start = today - timedelta(days=364)
        for w in range(52):
            days = []
            for d in range(7):
                day_date = start + timedelta(days=w * 7 + d)
                cnt = ((w * 3 + d * 5) % 9) if (w + d) % 3 != 0 else 0
                days.append({"date": day_date.isoformat(), "contributionCount": cnt, "weekday": d})
            weeks.append({"contributionDays": days})
        calendar = {"totalContributions": 126, "weeks": weeks}

    all_days = []
    for week in calendar["weeks"]:
        for day in week["contributionDays"]:
            all_days.append(day)

    total = calendar["totalContributions"]
    active_days = sum(1 for d in all_days if d["contributionCount"] > 0)
    total_days = len(all_days) or 365
    busiest_day = max((d["contributionCount"] for d in all_days), default=0)

    longest_streak = 0
    temp_streak = 0
    for d in all_days:
        if d["contributionCount"] > 0:
            temp_streak += 1
            longest_streak = max(longest_streak, temp_streak)
        else:
            temp_streak = 0

    current_streak = 0
    for d in reversed(all_days):
        if d["contributionCount"] > 0:
            current_streak += 1
        else:
            if d["date"] == today.isoformat() and current_streak == 0:
                continue
            break

    month_order = []
    month_map = {}
    for d in all_days:
        ym = d["date"][:7]
        if ym not in month_map:
            month_map[ym] = 0
            month_order.append(ym)
        month_map[ym] += d["contributionCount"]

    month_order = month_order[-12:]
    months = []
    for ym in month_order:
        dt = datetime.strptime(ym, "%Y-%m")
        months.append({"label": dt.strftime("%b"), "count": month_map[ym]})

    return {
        "total": total,
        "weeks": calendar["weeks"][-52:],
        "active_days": active_days,
        "total_days": total_days,
        "busiest_day": busiest_day,
        "current_streak": current_streak,
        "longest_streak": longest_streak,
        "months": months,
    }


def build_animated_face_dots(username: str):
    """Download GitHub avatar and convert into an animated halftone dot-matrix portrait."""
    url = f"https://github.com/{username}.png?size=240"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            img_bytes = resp.read()

        img = Image.open(io.BytesIO(img_bytes)).convert("L")
        # Slight contrast & sharpness boost so facial features pop clearly
        img = ImageOps.autocontrast(img, cutoff=2)
        img = ImageEnhance.Contrast(img).enhance(1.35)

        grid = 36
        img = img.resize((grid, grid), Image.Resampling.LANCZOS)
        pixels = img.load()

        dots = []
        size = 232.0
        step = size / grid
        origin_x = 615.0
        origin_y = 32.0
        center = (grid - 1) / 2.0
        max_r_mask = grid / 2.0

        for row in range(grid):
            for col in range(grid):
                # Soft circular portrait mask
                dist = ((row - center) ** 2 + (col - center) ** 2) ** 0.5
                if dist > max_r_mask:
                    continue

                brightness = pixels[col, row] / 255.0
                darkness = 1.0 - brightness

                # Soft edge fade near the outer circle
                edge_fade = max(0.0, min(1.0, (max_r_mask - dist) / 3.0))
                darkness *= edge_fade

                if darkness < 0.08:
                    continue

                r = 0.55 + (darkness ** 1.15) * 2.55
                cx = origin_x + col * step + step / 2.0
                cy = origin_y + row * step + step / 2.0

                # Wave delay across the face for smooth live animation
                delay = round((row * 0.045) + (col * 0.025), 2)
                # Subtle blue accent on select dark highlights, editorial charcoal for the rest
                is_accent = darkness > 0.78 and (row + col) % 5 == 0
                fill = "#2563EB" if is_accent else "#18181B"
                base_op = round(0.22 + darkness * 0.72, 2)
                peak_op = min(1.0, round(base_op + 0.22, 2))

                dots.append(
                    f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.2f}" fill="{fill}" opacity="{base_op}">'
                    f'<animate attributeName="opacity" values="{base_op};{peak_op};{base_op}" '
                    f'dur="3.6s" begin="{delay}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="r" values="{r:.2f};{r + 0.35:.2f};{r:.2f}" '
                    f'dur="3.6s" begin="{delay}s" repeatCount="indefinite"/>'
                    f"</circle>"
                )
        return "\n    ".join(dots)
    except Exception as e:
        print(f"Avatar halftone fallback triggered: {e}")
        return ""


def generate_hero_svg():
    """Card 1: Editorial Hero Card with Animated Halftone Face Portrait."""
    face_dots = build_animated_face_dots(USERNAME)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 296" width="100%">
  <defs>
    <style>
      .fade-up {{
        animation: fadeUp 0.8s ease-out forwards;
      }}
      @keyframes fadeUp {{
        from {{ opacity: 0; transform: translateY(12px); }}
        to {{ opacity: 1; transform: translateY(0); }}
      }}
    </style>
  </defs>

  <!-- Editorial Off-White Card -->
  <rect x="0" y="0" width="900" height="296" rx="22" fill="#F5F4F0"/>

  <!-- Top Role Pill -->
  <g class="fade-up">
    <circle cx="48" cy="48" r="4.5" fill="#2563EB">
      <animate attributeName="opacity" values="1;0.25;1" dur="1.6s" repeatCount="indefinite"/>
    </circle>
    <text x="62" y="52" fill="#71717A" font-family="SFMono-Regular, Consolas, monospace" font-size="11.5" font-weight="600" letter-spacing="1.6">BACKEND AI ENGINEER AT FLYRANK AI</text>
  </g>

  <!-- Giant Editorial Serif Name -->
  <g class="fade-up">
    <text x="44" y="128" fill="#111111" font-family="Georgia, 'Times New Roman', serif" font-size="64" font-weight="400" letter-spacing="-1.5">Abhishek</text>
    <text x="44" y="192" fill="#111111" font-family="Georgia, 'Times New Roman', serif" font-size="64" font-weight="400" letter-spacing="-1.5">Vishwakarma</text>
  </g>

  <!-- Clean Bio & Link -->
  <g class="fade-up">
    <text x="46" y="232" fill="#52525B" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="15">I build multi-agent AI systems, RAG pipelines, and</text>
    <text x="46" y="254" fill="#52525B" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="15">scalable LLM backends. AWS Student Builder Leader.</text>
    <text x="46" y="278" fill="#2563EB" font-family="SFMono-Regular, Consolas, monospace" font-size="12.5" font-weight="600">github.com/{USERNAME} ↗</text>
  </g>

  <!-- Right: Animated Halftone Face Portrait -->
  <g>
    {face_dots}
  </g>
</svg>"""
    with open("assets/hero.svg", "w", encoding="utf-8") as f:
        f.write(svg)


def generate_heatmap_svg(stats):
    """Card 2: 'Every day, in blue' Animated Contribution Heatmap."""
    weeks = stats["weeks"]
    palette = ["#E4E4E7", "#BFDBFE", "#60A5FA", "#2563EB", "#1D4ED8"]

    def color_for(c):
        if c == 0:
            return palette[0]
        if c <= 2:
            return palette[1]
        if c <= 5:
            return palette[2]
        if c <= 10:
            return palette[3]
        return palette[4]

    cells = []
    month_labels = []
    seen_months = set()
    start_x = 44
    start_y = 76
    step = 15.6

    for w_idx, week in enumerate(weeks):
        for day in week["contributionDays"]:
            d_idx = day["weekday"]
            x = start_x + w_idx * step
            y = start_y + d_idx * step
            c = day["contributionCount"]
            fill = color_for(c)
            delay = round(w_idx * 0.025, 3)

            if c > 0:
                cells.append(
                    f'<rect x="{x:.1f}" y="{y:.1f}" width="11.5" height="11.5" rx="2.5" fill="{fill}" opacity="0">'
                    f'<animate attributeName="opacity" from="0" to="1" dur="0.45s" begin="{delay}s" fill="freeze"/>'
                    f"</rect>"
                )
            else:
                cells.append(
                    f'<rect x="{x:.1f}" y="{y:.1f}" width="11.5" height="11.5" rx="2.5" fill="{fill}"/>'
                )

            ym = day["date"][:7]
            if d_idx == 0 and ym not in seen_months and w_idx < 50:
                seen_months.add(ym)
                mlabel = datetime.strptime(ym, "%Y-%m").strftime("%b")
                month_labels.append(
                    f'<text x="{x:.1f}" y="202" fill="#71717A" font-family="SFMono-Regular, Consolas, monospace" font-size="10.5">{mlabel}</text>'
                )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 222" width="100%">
  <rect x="0" y="0" width="900" height="222" rx="22" fill="#F5F4F0"/>
  <text x="44" y="48" fill="#111111" font-family="Georgia, 'Times New Roman', serif" font-size="28">Every day, <tspan font-style="italic" fill="#2563EB">in blue</tspan></text>
  <circle cx="725" cy="40" r="3.5" fill="#2563EB">
    <animate attributeName="opacity" values="1;0.2;1" dur="1.8s" repeatCount="indefinite"/>
  </circle>
  <text x="856" y="44" text-anchor="end" fill="#71717A" font-family="SFMono-Regular, Consolas, monospace" font-size="11" letter-spacing="1.4">REFRESHED DAILY</text>
  {"".join(cells)}
  {"".join(month_labels)}
  <text x="735" y="202" text-anchor="end" fill="#71717A" font-family="SFMono-Regular, Consolas, monospace" font-size="10.5">less</text>
  <rect x="744" y="193" width="10" height="10" rx="2" fill="#E4E4E7"/>
  <rect x="758" y="193" width="10" height="10" rx="2" fill="#BFDBFE"/>
  <rect x="772" y="193" width="10" height="10" rx="2" fill="#60A5FA"/>
  <rect x="786" y="193" width="10" height="10" rx="2" fill="#2563EB"/>
  <rect x="800" y="193" width="10" height="10" rx="2" fill="#1D4ED8"/>
  <text x="818" y="202" fill="#71717A" font-family="SFMono-Regular, Consolas, monospace" font-size="10.5">more</text>
</svg>"""
    with open("assets/heatmap.svg", "w", encoding="utf-8") as f:
        f.write(svg)


def generate_stats_svg(stats):
    """Card 3: Monthly Animated Bar Chart + Editorial Serif Metrics."""
    months = stats["months"]
    max_val = max((m["count"] for m in months), default=1) or 1
    max_idx = max(range(len(months)), key=lambda i: months[i]["count"]) if months else 0

    bars = []
    base_y = 264
    max_h = 122
    start_x = 44
    bar_w = 34
    gap = 12

    for i, m in enumerate(months):
        h = max(10, int((m["count"] / max_val) * max_h))
        x = start_x + i * (bar_w + gap)
        y = base_y - h
        is_peak = i == max_idx and m["count"] > 0
        fill = "#2563EB" if is_peak else "#18181B"
        delay = round(i * 0.06, 2)

        bars.append(
            f'<rect x="{x}" y="{base_y}" width="{bar_w}" height="0" rx="6" fill="{fill}">'
            f'<animate attributeName="height" from="0" to="{h}" dur="0.75s" begin="{delay}s" fill="freeze"/>'
            f'<animate attributeName="y" from="{base_y}" to="{y}" dur="0.75s" begin="{delay}s" fill="freeze"/>'
            f"</rect>"
        )
        if is_peak:
            bars.append(
                f'<text x="{x + bar_w / 2}" y="{y - 8}" text-anchor="middle" fill="#2563EB" '
                f'font-family="SFMono-Regular, Consolas, monospace" font-size="11.5" font-weight="700">{m["count"]:,}</text>'
            )
        bars.append(
            f'<text x="{x + bar_w / 2}" y="{base_y + 20}" text-anchor="middle" fill="#71717A" '
            f'font-family="SFMono-Regular, Consolas, monospace" font-size="11">{m["label"]}</text>'
        )

    streak_label = (
        "current streak, and the longest"
        if stats["current_streak"] >= stats["longest_streak"] and stats["current_streak"] > 0
        else f"longest streak ({stats['current_streak']}d current)"
    )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 306" width="100%">
  <rect x="0" y="0" width="900" height="306" rx="22" fill="#F5F4F0"/>
  <text x="44" y="46" fill="#71717A" font-family="SFMono-Regular, Consolas, monospace" font-size="11.5" letter-spacing="1.6">THE LAST 12 MONTHS ON GITHUB</text>
  <text x="44" y="102" fill="#111111" font-family="Georgia, 'Times New Roman', serif" font-size="48">{stats["total"]:,} <tspan font-style="italic">contributions</tspan></text>
  {"".join(bars)}
  <g transform="translate(650, 0)">
    <text x="0" y="88" fill="#111111" font-family="Georgia, 'Times New Roman', serif" font-size="38">{stats["longest_streak"]} <tspan font-style="italic">days</tspan></text>
    <text x="0" y="110" fill="#71717A" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13">{streak_label}</text>
    <text x="0" y="176" fill="#111111" font-family="Georgia, 'Times New Roman', serif" font-size="38">{stats["active_days"]} <tspan fill="#A1A1AA" font-size="30">/ {stats["total_days"]}</tspan></text>
    <text x="0" y="198" fill="#71717A" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13">days with a commit</text>
    <text x="0" y="262" fill="#111111" font-family="Georgia, 'Times New Roman', serif" font-size="38">{stats["busiest_day"]}</text>
    <text x="0" y="284" fill="#71717A" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13">on the busiest day</text>
  </g>
</svg>"""
    with open("assets/stats.svg", "w", encoding="utf-8") as f:
        f.write(svg)


def generate_bento_svg():
    """Card 4: The 3 Bold Color Bento Cards (Blue / Red / Yellow)."""
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 220" width="100%">
  <g>
    <rect x="0" y="0" width="288" height="220" rx="22" fill="#2563EB"/>
    <text x="26" y="38" fill="#DBEAFE" font-family="SFMono-Regular, Consolas, monospace" font-size="11.5" font-weight="700" letter-spacing="1.6">BUILD</text>
    <text x="252" y="40" fill="#FFFFFF" font-family="sans-serif" font-size="18">→
      <animateTransform attributeName="transform" type="translate" values="0 0; 5 0; 0 0" dur="1.8s" repeatCount="indefinite"/>
    </text>
    <text x="26" y="114" fill="#FFFFFF" font-family="Georgia, 'Times New Roman', serif" font-size="40">3+ <tspan font-style="italic">AI systems</tspan></text>
    <text x="26" y="154" fill="#EFF6FF" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13.5" font-weight="500">ResearchMind Multi-Agent, NEXUS</text>
    <text x="26" y="174" fill="#EFF6FF" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13.5" font-weight="500">JARVIS Voice AI &amp; Medical RAG.</text>
  </g>
  <g>
    <rect x="306" y="0" width="288" height="220" rx="22" fill="#EF332B"/>
    <text x="332" y="38" fill="#FEE2E2" font-family="SFMono-Regular, Consolas, monospace" font-size="11.5" font-weight="700" letter-spacing="1.6">LEAD</text>
    <text x="558" y="40" fill="#FFFFFF" font-family="sans-serif" font-size="18">→
      <animateTransform attributeName="transform" type="translate" values="0 0; 5 0; 0 0" dur="1.8s" begin="0.3s" repeatCount="indefinite"/>
    </text>
    <text x="332" y="114" fill="#FFFFFF" font-family="Georgia, 'Times New Roman', serif" font-size="40">AWS <tspan font-style="italic">Leader</tspan></text>
    <text x="332" y="154" fill="#FEF2F2" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13.5" font-weight="500">AWS Student Builder Group Leader</text>
    <text x="332" y="174" fill="#FEF2F2" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13.5" font-weight="500">@ RGPV &amp; Backend Intern @ FlyRank AI.</text>
  </g>
  <g>
    <rect x="612" y="0" width="288" height="220" rx="22" fill="#FACC15"/>
    <text x="638" y="38" fill="#422006" font-family="SFMono-Regular, Consolas, monospace" font-size="11.5" font-weight="700" letter-spacing="1.6">MILESTONES</text>
    <text x="864" y="40" fill="#18181B" font-family="sans-serif" font-size="18">→
      <animateTransform attributeName="transform" type="translate" values="0 0; 5 0; 0 0" dur="1.8s" begin="0.6s" repeatCount="indefinite"/>
    </text>
    <text x="638" y="114" fill="#111111" font-family="Georgia, 'Times New Roman', serif" font-size="40">Top <tspan font-style="italic">1,000</tspan></text>
    <text x="638" y="154" fill="#27272A" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13.5" font-weight="500">EricssonEdge Academia 3.0, Amazon</text>
    <text x="638" y="174" fill="#27272A" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13.5" font-weight="500">ML Summer School &amp; SIH Builder.</text>
  </g>
</svg>"""
    with open("assets/bento.svg", "w", encoding="utf-8") as f:
        f.write(svg)


def generate_coding_svg():
    """Card 5: 'What I'm coding' 3-Card Showcase."""
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 242" width="100%">
  <text x="2" y="34" fill="#F4F4F5" font-family="Georgia, 'Times New Roman', serif" font-size="30">What I'm <tspan font-style="italic">coding</tspan></text>
  <g transform="translate(0, 56)">
    <rect x="0" y="0" width="288" height="184" rx="20" fill="#F5F4F0"/>
    <rect x="24" y="28" width="9" height="9" rx="2.5" fill="#2563EB">
      <animate attributeName="opacity" values="1;0.3;1" dur="2s" repeatCount="indefinite"/>
    </rect>
    <text x="42" y="37" fill="#111111" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="17" font-weight="700">research-mind</text>
    <text x="24" y="72" fill="#52525B" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13.5">Autonomous multi-agent research</text>
    <text x="24" y="92" fill="#52525B" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13.5">system using LangGraph ReAct,</text>
    <text x="24" y="112" fill="#52525B" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13.5">Gemini 2.5, Tavily &amp; Firecrawl.</text>
    <text x="24" y="158" fill="#71717A" font-family="SFMono-Regular, Consolas, monospace" font-size="12">Python  ·  LangGraph  ·  live</text>
  </g>
  <g transform="translate(306, 56)">
    <rect x="0" y="0" width="288" height="184" rx="20" fill="#F5F4F0"/>
    <rect x="24" y="28" width="9" height="9" rx="2.5" fill="#EF332B">
      <animate attributeName="opacity" values="1;0.3;1" dur="2s" begin="0.4s" repeatCount="indefinite"/>
    </rect>
    <text x="42" y="37" fill="#111111" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="17" font-weight="700">nexus-voice-ai</text>
    <text x="24" y="72" fill="#52525B" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13.5">JARVIS-inspired bilingual English</text>
    <text x="24" y="92" fill="#52525B" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13.5">&amp; Hindi AI voice assistant with</text>
    <text x="24" y="112" fill="#52525B" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13.5">animated PyQt5 Arc Reactor HUD.</text>
    <text x="24" y="158" fill="#71717A" font-family="SFMono-Regular, Consolas, monospace" font-size="12">Python  ·  Groq  ·  PyQt5</text>
  </g>
  <g transform="translate(612, 56)">
    <rect x="0" y="0" width="288" height="184" rx="20" fill="#F5F4F0"/>
    <rect x="24" y="28" width="9" height="9" rx="2.5" fill="#FACC15">
      <animate attributeName="opacity" values="1;0.3;1" dur="2s" begin="0.8s" repeatCount="indefinite"/>
    </rect>
    <text x="42" y="37" fill="#111111" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="17" font-weight="700">medical-rag-bot</text>
    <text x="24" y="72" fill="#52525B" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13.5">End-to-end AI healthcare chatbot</text>
    <text x="24" y="92" fill="#52525B" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13.5">for symptom triage, EHR access,</text>
    <text x="24" y="112" fill="#52525B" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13.5">and automated appointment flows.</text>
    <text x="24" y="158" fill="#71717A" font-family="SFMono-Regular, Consolas, monospace" font-size="12">Python  ·  RAG  ·  Pinecone</text>
  </g>
</svg>"""
    with open("assets/coding.svg", "w", encoding="utf-8") as f:
        f.write(svg)


if __name__ == "__main__":
    calendar = fetch_github_contributions(USERNAME, TOKEN)
    stats = compute_stats(calendar)
    generate_hero_svg()
    generate_heatmap_svg(stats)
    generate_stats_svg(stats)
    generate_bento_svg()
    generate_coding_svg()
    print(f"Generated all 5 animated Bento SVGs with halftone face for {USERNAME}")
