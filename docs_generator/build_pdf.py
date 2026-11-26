# -*- coding: utf-8 -*-
"""
Master Build Script to assemble all 31 sections and render the Complete Project Interview Preparation PDF via headless Edge.
"""

import os
import sys
import subprocess
from styles import CSS_STYLES
import sections_part1 as p1
import sections_part2 as p2
import sections_part3 as p3
import sections_part4 as p4

def generate_full_html():
    sections = [
        p1.get_cover_page(),
        p1.get_section_1(),
        p1.get_section_2(),
        p1.get_section_3(),
        p1.get_section_4(),
        p1.get_section_5(),
        p1.get_section_6(),
        p1.get_section_7(),
        p1.get_section_8(),
        p2.get_section_9(),
        p2.get_section_10(),
        p2.get_section_11(),
        p2.get_section_12(),
        p2.get_section_13(),
        p2.get_section_14(),
        p2.get_section_15(),
        p3.get_section_16(),
        p3.get_section_17(),
        p3.get_section_18(),
        p3.get_section_19(),
        p3.get_section_20(),
        p3.get_section_21(),
        p3.get_section_22(),
        p3.get_section_23(),
        p3.get_section_24(),
        p4.get_section_25(),
        p4.get_section_26(),
        p4.get_section_27(),
        p4.get_section_28(),
        p4.get_section_29(),
        p4.get_section_30(),
        p4.get_section_31()
    ]

    html_parts = [
        "<!DOCTYPE html>",
        "<html lang='en'>",
        "<head>",
        "<meta charset='utf-8'>",
        "<title>Bank Fraud Detection System — Complete Project Interview Preparation Guide</title>",
        f"<style>{CSS_STYLES}</style>",
        "</head>",
        "<body>",
        "\n<div class='page-break'></div>\n".join(sections),
        "</body>",
        "</html>"
    ]
    return "\n".join(html_parts)

def build_pdf():
    workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    html_path = os.path.join(workspace_root, "Bank_Fraud_Detection_Interview_Preparation_Guide.html")
    pdf_path = os.path.join(workspace_root, "Bank_Fraud_Detection_Complete_Project_Interview_Preparation_Guide.pdf")

    print("[1/3] Generating comprehensive interview dossier HTML...")
    full_html = generate_full_html()
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"      HTML generated ({len(full_html):,} characters) at: {html_path}")

    print("[2/3] Rendering publication-quality PDF via Microsoft Edge Headless...")
    edge_paths = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        "msedge.exe"
    ]
    edge_bin = None
    for p in edge_paths:
        if os.path.exists(p):
            edge_bin = p
            break
    if not edge_bin:
        edge_bin = "msedge.exe"

    file_url = "file:///" + html_path.replace(os.sep, "/")
    cmd = [
        edge_bin,
        "--headless",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        file_url
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print("Edge rendering error:", result.stderr)
        sys.exit(result.returncode)

    if not os.path.exists(pdf_path):
        print("PDF was not created!")
        sys.exit(1)

    file_size_kb = os.path.getsize(pdf_path) / 1024
    print(f"[3/3] PDF successfully built! Size: {file_size_kb:,.1f} KB")
    print(f"      Saved to: {pdf_path}")

if __name__ == "__main__":
    build_pdf()
