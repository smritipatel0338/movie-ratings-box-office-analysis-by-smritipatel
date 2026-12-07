from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

Path("docs").mkdir(parents=True, exist_ok=True)

fig, ax = plt.subplots(figsize=(13, 8.5), dpi=200)
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis("off")
fig.patch.set_facecolor("#F8FAFC")

ax.text(50, 96, "Star Schema Diagram - Movie Ratings & Box-Office Analysis",
        ha="center", va="center", fontsize=16, fontweight="bold", color="#0F172A")
ax.text(50, 92.5, "1:1 dim_movie <-> fact_box_office  |  1:N dim_movie -> bridge_movie_genre  |  N:1 bridge_movie_genre -> dim_genre",
        ha="center", va="center", fontsize=10, color="#475569")

def draw_entity(x, y, w, h, title, header_color, border_color, fields):
    card = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.2",
                          facecolor="#FFFFFF", edgecolor=border_color, linewidth=2)
    ax.add_patch(card)
    hdr_h = 5.2
    hdr = FancyBboxPatch((x, y + h - hdr_h), w, hdr_h, boxstyle="round,pad=0.4,rounding_size=1.2",
                         facecolor=header_color, edgecolor=border_color, linewidth=1.8)
    ax.add_patch(hdr)
    ax.text(x + w / 2, y + h - hdr_h / 2, title,
            ha="center", va="center", fontsize=11.5, fontweight="bold", color="#FFFFFF")
    start_y = y + h - hdr_h - 3.2
    step = (h - hdr_h - 2.0) / max(len(fields), 1)
    for i, (badge, fname, ftype) in enumerate(fields):
        fy = start_y - i * step
        if badge == "PK,FK":
            b_col, b_txt = "#FEF3C7", "#92400E"
        elif badge == "PK":
            b_col, b_txt = "#DBEAFE", "#1E40AF"
        else:
            b_col, b_txt = "#F1F5F9", "#334155"
        if badge:
            b_patch = FancyBboxPatch((x + 1.2, fy - 1.3), 5.2, 2.6,
                                     boxstyle="round,pad=0.15,rounding_size=0.5",
                                     facecolor=b_col, edgecolor="none")
            ax.add_patch(b_patch)
            ax.text(x + 3.8, fy, badge, ha="center", va="center",
                    fontsize=7.2, fontweight="bold", color=b_txt)
        ax.text(x + 7.5, fy, fname, ha="left", va="center",
                fontsize=9.2, fontweight="bold" if "PK" in badge or "FK" in badge else "normal",
                color="#0F172A")
        ax.text(x + w - 1.2, fy, ftype, ha="right", va="center",
                fontsize=8.2, color="#64748B")

draw_entity(
    6, 52, 34, 33,
    "dim_movie", "#1E3A8A", "#1E3A8A",
    [
        ("PK", "movie_id", "NUMBER(12)"),
        ("", "title", "VARCHAR2(300)"),
        ("", "release_date", "DATE"),
        ("", "release_year", "NUMBER(4)"),
    ]
)

draw_entity(
    56, 44, 38, 43,
    "fact_box_office", "#0F766E", "#0F766E",
    [
        ("PK,FK", "movie_id", "NUMBER(12)"),
        ("", "budget", "NUMBER(18,2)"),
        ("", "revenue", "NUMBER(18,2)"),
        ("", "profit", "NUMBER(18,2)"),
        ("", "roi_pct", "NUMBER(12,2)"),
        ("", "rating", "NUMBER(4,2)"),
        ("", "vote_count", "NUMBER(12)"),
        ("", "is_valid_financial", "NUMBER(1)"),
    ]
)

draw_entity(
    6, 8, 34, 27,
    "bridge_movie_genre", "#4338CA", "#4338CA",
    [
        ("PK,FK", "movie_id", "NUMBER(12)"),
        ("PK,FK", "genre_id", "NUMBER(10)"),
    ]
)

draw_entity(
    56, 10, 38, 23,
    "dim_genre", "#7C2D12", "#7C2D12",
    [
        ("PK", "genre_id", "NUMBER(10)"),
        ("", "genre_name", "VARCHAR2(100)"),
    ]
)

ax.annotate("", xy=(56, 68.5), xytext=(40, 68.5),
            arrowprops=dict(arrowstyle="<->", color="#0F766E", lw=2.2))
ax.text(48, 71.2, "1 : 1", ha="center", va="center", fontsize=10, fontweight="bold",
        color="#0F766E", bbox=dict(boxstyle="round,pad=0.2", facecolor="#CCFBF1", edgecolor="#0F766E", lw=1))
ax.text(48, 65.5, "movie_id", ha="center", va="center", fontsize=8.5, color="#334155")

ax.annotate("", xy=(23, 35), xytext=(23, 52),
            arrowprops=dict(arrowstyle="->", color="#4338CA", lw=2.2))
ax.text(17.5, 43.5, "1 : N", ha="center", va="center", fontsize=10, fontweight="bold",
        color="#4338CA", bbox=dict(boxstyle="round,pad=0.2", facecolor="#E0E7FF", edgecolor="#4338CA", lw=1))
ax.text(29.5, 43.5, "movie_id", ha="center", va="center", fontsize=8.5, color="#334155")

ax.annotate("", xy=(56, 21.5), xytext=(40, 21.5),
            arrowprops=dict(arrowstyle="->", color="#7C2D12", lw=2.2))
ax.text(48, 24.2, "N : 1", ha="center", va="center", fontsize=10, fontweight="bold",
        color="#7C2D12", bbox=dict(boxstyle="round,pad=0.2", facecolor="#FFEDD5", edgecolor="#7C2D12", lw=1))
ax.text(48, 18.5, "genre_id", ha="center", va="center", fontsize=8.5, color="#334155")

plt.tight_layout()
plt.savefig("docs/star_schema_diagram.png", dpi=200, bbox_inches="tight")
print("Saved docs/star_schema_diagram.png")