#!/usr/bin/env python3
"""
FDE Course — YouTube Thumbnail Generator CLI
Renders professional 1280x720 (or 1920x1080) YouTube video thumbnails in the FDE dark cyan/glassmorphism theme.
"""

import argparse
import os
from PIL import Image, ImageDraw, ImageFont

BG_DARK = (11, 17, 32)        # #0B1120
CARD_BG = (19, 29, 49)        # #131D31
CARD_PILL = (30, 41, 59)      # #1E293B
BORDER_MUTED = (51, 65, 85)   # #334155
TEXT_WHITE = (248, 250, 252)  # #F8FAFC
TEXT_MUTED = (148, 163, 184)  # #94A3B8
CYAN_ACCENT = (56, 189, 248)  # #38BDF8
PURPLE_ACCENT = (168, 85, 247) # #A855F7
GREEN_ACCENT = (16, 185, 129)  # #10B981
AMBER_ACCENT = (245, 158, 11)  # #F59E0B

PRESETS = {
    "orientation": {
        "series": "FORWARD DEPLOYED ENGINEER",
        "badge": "AI-CORE | COURSE ORIENTATION",
        "title1": "THE COMPLETE",
        "title2": "AI-CORE ROADMAP",
        "subtitle": "0 to Production Enterprise AI • The Full Architecture Journey",
        "accent": CYAN_ACCENT,
        "card_head": "FULL CURRICULUM",
        "tags": ["LLM CORE", "RAG PIPELINES", "AI AGENTS", "MCP SERVERS"]
    },
    "m1": {
        "series": "FORWARD DEPLOYED ENGINEER",
        "badge": "AI-CORE | MODULE 01",
        "title1": "LLM FOUNDATIONS",
        "title2": "& KV CACHE MATH",
        "subtitle": "Prefill vs Decode • vLLM PagedAttention • Jevons Paradox",
        "accent": CYAN_ACCENT,
        "card_head": "INFERENCE ENGINE",
        "tags": ["vLLM", "DSPy", "PagedAttention", "DeepSeek R1"]
    },
    "m2": {
        "series": "FORWARD DEPLOYED ENGINEER",
        "badge": "AI-CORE | MODULE 02",
        "title1": "RAG DEEP DIVE",
        "title2": "& GRAPHRAG",
        "subtitle": "ColBERT MaxSim • Hybrid Search & RRF • Access Control",
        "accent": CYAN_ACCENT,
        "card_head": "RETRIEVAL SYSTEM",
        "tags": ["ColBERT", "GraphRAG", "Jina Reader", "Contextual RAG"]
    },
    "m3": {
        "series": "FORWARD DEPLOYED ENGINEER",
        "badge": "AI-CORE | MODULE 03",
        "title1": "AI AGENTS &",
        "title2": "AUTONOMOUS SWE",
        "subtitle": "The 5 Frameworks • LangGraph State • Devin Architecture",
        "accent": PURPLE_ACCENT,
        "card_head": "AGENTIC FLEET",
        "tags": ["LangGraph", "CrewAI", "AutoGen", "Devin Architecture"]
    },
    "m4": {
        "series": "FORWARD DEPLOYED ENGINEER",
        "badge": "AI-CORE | MODULE 04",
        "title1": "MODEL CONTEXT",
        "title2": "PROTOCOL (MCP)",
        "subtitle": "FastMCP • Remote SSE in Kubernetes • API Gateway Tool Security",
        "accent": CYAN_ACCENT,
        "card_head": "TOOL PROTOCOL",
        "tags": ["FastMCP", "Remote SSE", "mTLS Gateway", "Audit Logs"]
    },
    "m5": {
        "series": "FORWARD DEPLOYED ENGINEER",
        "badge": "AI-CORE | MODULE 05",
        "title1": "SYSTEMS GLUE &",
        "title2": "BROWSER-USE",
        "subtitle": "n8n Webhook Buses • Driving Legacy Enterprise Portals Without APIs",
        "accent": GREEN_ACCENT,
        "card_head": "ENTERPRISE GLUE",
        "tags": ["n8n Workflows", "Browser-Use", "Playwright", "Event Buses"]
    },
    "m6": {
        "series": "FORWARD DEPLOYED ENGINEER",
        "badge": "AI-CORE | MODULE 06",
        "title1": "EVALUATION &",
        "title2": "RED-TEAMING",
        "subtitle": "Evol-Instruct Synthetic Sets • Calibrated Judges • Promptfoo Pen-Testing",
        "accent": AMBER_ACCENT,
        "card_head": "PRODUCTION GATES",
        "tags": ["Evol-Instruct", "LLM-Judge", "Promptfoo", "0.0% ASR Gate"]
    }
}

def get_font(size: int, bold: bool = False):
    font_paths = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/Library/Fonts/Arial.ttf"
    ]
    for p in font_paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                continue
    return ImageFont.load_default()

def render_thumbnail(config: dict, width: int = 1280, height: int = 720, output_path: str = "thumbnail.png"):
    img = Image.new("RGB", (width, height), BG_DARK)
    draw = ImageDraw.Draw(img)

    scale = width / 1280.0
    accent = config.get("accent", CYAN_ACCENT)

    # 1. Subtle Circuit Grid
    grid_spacing = int(60 * scale)
    grid_color = (15, 23, 42)
    for x in range(0, width, grid_spacing):
        draw.line([(x, 0), (x, height)], fill=grid_color, width=1)
    for y in range(0, height, grid_spacing):
        draw.line([(0, y), (width, y)], fill=grid_color, width=1)

    # 2. Glowing Borders (Top & Left)
    draw.rectangle([(0, 0), (width, int(8 * scale))], fill=accent)
    draw.rectangle([(0, 0), (int(10 * scale), height)], fill=accent)

    # 3. Series Text (Small Top)
    series_font = get_font(int(20 * scale), bold=True)
    draw.text((int(70 * scale), int(60 * scale)), config["series"], font=series_font, fill=TEXT_MUTED)

    # 4. Badge Pill
    badge_x = int(70 * scale)
    badge_y = int(95 * scale)
    badge_w = int(290 * scale)
    badge_h = int(42 * scale)
    draw.rounded_rectangle([badge_x, badge_y, badge_x + badge_w, badge_y + badge_h], radius=int(21 * scale), fill=accent)
    badge_font = get_font(int(16 * scale), bold=True)
    draw.text((badge_x + int(24 * scale), badge_y + int(11 * scale)), config["badge"], font=badge_font, fill=BG_DARK)

    # 5. Big Impact Title Line 1 (White)
    title_font = get_font(int(64 * scale), bold=True)
    draw.text((int(70 * scale), int(175 * scale)), config["title1"], font=title_font, fill=TEXT_WHITE)

    # 6. Big Impact Title Line 2 (Accent)
    draw.text((int(70 * scale), int(255 * scale)), config["title2"], font=title_font, fill=accent)

    # 7. Subtitle Hook
    sub_font = get_font(int(21 * scale), bold=False)
    draw.text((int(70 * scale), int(350 * scale)), config["subtitle"], font=sub_font, fill=TEXT_MUTED)

    # 8. Right Glassmorphism Card
    card_x = int(800 * scale)
    card_y = int(80 * scale)
    card_w = int(420 * scale)
    card_h = int(560 * scale)
    draw.rounded_rectangle([card_x, card_y, card_x + card_w, card_y + card_h], radius=int(20 * scale), fill=CARD_BG, outline=accent, width=int(2 * scale))

    # Card Headline
    card_title_font = get_font(int(24 * scale), bold=True)
    draw.text((card_x + int(30 * scale), card_y + int(35 * scale)), config.get("card_head", "PRODUCTION ARCHITECTURE"), font=card_title_font, fill=TEXT_WHITE)

    # 4 Tech Pills
    tags = config.get("tags", ["FAST", "ENTERPRISE", "ZERO-COST", "PROD"])
    tag_font = get_font(int(17 * scale), bold=True)
    for i, tag in enumerate(tags):
        pill_y = card_y + int((105 + i * 80) * scale)
        pill_w = int(360 * scale)
        pill_h = int(58 * scale)
        draw.rounded_rectangle(
            [card_x + int(30 * scale), pill_y, card_x + int(30 * scale) + pill_w, pill_y + pill_h],
            radius=int(12 * scale),
            fill=CARD_PILL,
            outline=BORDER_MUTED,
            width=1
        )
        pill_color = accent if i == 0 else TEXT_WHITE
        draw.text((card_x + int(55 * scale), pill_y + int(18 * scale)), f"⚡  {tag}", font=tag_font, fill=pill_color)

    # Card Footer Watermark
    wm_font = get_font(int(13 * scale), bold=True)
    draw.text((card_x + int(90 * scale), card_y + card_h - int(35 * scale)), "4K • ZERO-COST • HANDS-ON REPO", font=wm_font, fill=TEXT_MUTED)

    # Save Image
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    img.save(output_path, "PNG")
    print(f"✅ Generated YouTube Thumbnail: {output_path} ({width}x{height})")

def main():
    parser = argparse.ArgumentParser(description="Generate YouTube Thumbnail for FDE Course")
    parser.add_argument("--preset", choices=list(PRESETS.keys()), default="m2", help="Module preset to render")
    parser.add_argument("--width", type=int, default=1280, help="Width in pixels (default: 1280)")
    parser.add_argument("--height", type=int, default=720, help="Height in pixels (default: 720)")
    parser.add_argument("--out", type=str, default="", help="Output image path")
    parser.add_argument("--title1", type=str, default="", help="Override Title Line 1")
    parser.add_argument("--title2", type=str, default="", help="Override Title Line 2")
    parser.add_argument("--badge", type=str, default="", help="Override Badge text")
    parser.add_argument("--all", action="store_true", help="Render all presets into output directory")

    args = parser.parse_args()
    base_dir = "/Users/adarshchaudhary/Desktop/learning/ai-core/00-course-orientation-and-journey/thumbnails"

    if args.all:
        for key, conf in PRESETS.items():
            out_file = os.path.join(base_dir, f"thumbnail_{key}.png")
            render_thumbnail(conf, width=args.width, height=args.height, output_path=out_file)
        return

    config = PRESETS[args.preset].copy()
    if args.title1: config["title1"] = args.title1
    if args.title2: config["title2"] = args.title2
    if args.badge: config["badge"] = args.badge

    out_file = args.out or os.path.join(base_dir, f"thumbnail_{args.preset}.png")
    render_thumbnail(config, width=args.width, height=args.height, output_path=out_file)

if __name__ == "__main__":
    main()
