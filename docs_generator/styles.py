# -*- coding: utf-8 -*-
"""
Print and PDF CSS Stylesheet for Bank Fraud Detection Interview Preparation Guide.
"""

CSS_STYLES = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

@page {
    size: A4;
    margin: 20mm 15mm 20mm 15mm;
    @bottom-right {
        content: counter(page);
        font-family: 'Inter', sans-serif;
        font-size: 8pt;
        color: #64748b;
    }
    @bottom-left {
        content: "Bank Fraud Detection System — Technical Interview Dossier";
        font-family: 'Inter', sans-serif;
        font-size: 8pt;
        color: #94a3b8;
    }
}

* {
    box-sizing: border-box;
}

body {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    font-size: 9.5pt;
    line-height: 1.55;
    color: #1e293b;
    background-color: #ffffff;
    margin: 0;
    padding: 0;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
}

/* Cover Page */
.cover-page {
    height: 100vh;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    background: linear-gradient(145deg, #090d16 0%, #0f172a 40%, #1e1b4b 100%);
    color: #ffffff;
    padding: 50px 40px;
    page-break-after: always;
    border-radius: 8px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.3);
}

.cover-header {
    border-bottom: 2px solid #3b82f6;
    padding-bottom: 20px;
}

.cover-badge {
    display: inline-block;
    background: rgba(59, 130, 246, 0.2);
    border: 1px solid #3b82f6;
    color: #60a5fa;
    font-size: 9pt;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    padding: 6px 14px;
    border-radius: 9999px;
    margin-bottom: 15px;
}

.cover-title {
    font-size: 28pt;
    font-weight: 800;
    line-height: 1.15;
    color: #ffffff;
    margin: 0 0 10px 0;
    letter-spacing: -0.5px;
}

.cover-subtitle {
    font-size: 13pt;
    font-weight: 400;
    color: #94a3b8;
    margin: 0;
    line-height: 1.4;
}

.cover-meta-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 15px;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
    padding: 20px;
    border-radius: 8px;
    margin: 30px 0;
}

.cover-meta-item strong {
    display: block;
    color: #38bdf8;
    font-size: 8.5pt;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 3px;
}

.cover-meta-item span {
    font-size: 10pt;
    color: #f1f5f9;
}

.cover-footer {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    border-top: 1px solid rgba(255, 255, 255, 0.15);
    padding-top: 20px;
    font-size: 9pt;
    color: #94a3b8;
}

/* Headings */
h1 {
    font-size: 18pt;
    font-weight: 800;
    color: #0f172a;
    border-bottom: 2.5px solid #2563eb;
    padding-bottom: 8px;
    margin-top: 28px;
    margin-bottom: 14px;
    page-break-after: avoid;
    letter-spacing: -0.3px;
}

h2 {
    font-size: 13pt;
    font-weight: 700;
    color: #1e293b;
    border-left: 4px solid #3b82f6;
    padding-left: 10px;
    margin-top: 20px;
    margin-bottom: 10px;
    page-break-after: avoid;
}

h3 {
    font-size: 11pt;
    font-weight: 600;
    color: #334155;
    margin-top: 14px;
    margin-bottom: 6px;
    page-break-after: avoid;
}

p {
    margin-top: 0;
    margin-bottom: 10px;
    text-align: justify;
}

ul, ol {
    margin-top: 0;
    margin-bottom: 10px;
    padding-left: 20px;
}

li {
    margin-bottom: 4px;
}

/* Callout Boxes */
.callout {
    padding: 12px 16px;
    border-radius: 6px;
    margin: 12px 0;
    font-size: 9pt;
    page-break-inside: avoid;
}

.callout-info {
    background-color: #eff6ff;
    border-left: 4px solid #3b82f6;
    color: #1e40af;
}

.callout-tip {
    background-color: #f0fdf4;
    border-left: 4px solid #10b981;
    color: #065f46;
}

.callout-warning {
    background-color: #fffbeb;
    border-left: 4px solid #f59e0b;
    color: #92400e;
}

.callout-danger {
    background-color: #fef2f2;
    border-left: 4px solid #ef4444;
    color: #991b1b;
}

.callout-interview {
    background-color: #f8fafc;
    border: 1px solid #cbd5e1;
    border-left: 4px solid #6366f1;
    color: #312e81;
}

.callout-title {
    font-weight: 700;
    margin-bottom: 4px;
    display: flex;
    align-items: center;
    gap: 6px;
}

/* Tables */
table {
    width: 100%;
    border-collapse: collapse;
    margin: 12px 0;
    font-size: 8.5pt;
    page-break-inside: avoid;
}

th, td {
    padding: 8px 10px;
    border: 1px solid #e2e8f0;
    text-align: left;
    vertical-align: top;
}

th {
    background-color: #f1f5f9;
    color: #0f172a;
    font-weight: 700;
    text-transform: uppercase;
    font-size: 7.8pt;
    letter-spacing: 0.5px;
}

tr:nth-child(even) td {
    background-color: #f8fafc;
}

/* Code Blocks */
pre {
    background-color: #0f172a;
    color: #f8fafc;
    padding: 12px 14px;
    border-radius: 6px;
    font-family: 'JetBrains Mono', Consolas, Monaco, monospace;
    font-size: 8pt;
    line-height: 1.45;
    overflow-x: auto;
    margin: 10px 0;
    border: 1px solid #1e293b;
    page-break-inside: avoid;
    white-space: pre-wrap;
    word-break: break-all;
}

code {
    font-family: 'JetBrains Mono', Consolas, Monaco, monospace;
    font-size: 8.2pt;
    background-color: #f1f5f9;
    color: #0f172a;
    padding: 1.5px 4px;
    border-radius: 4px;
    border: 1px solid #e2e8f0;
}

pre code {
    background-color: transparent;
    color: inherit;
    padding: 0;
    border: none;
}

/* ASCII / Diagram box */
.diagram-box {
    background: #090d16;
    color: #38bdf8;
    border: 1px solid #1e293b;
    padding: 14px;
    border-radius: 6px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 7.8pt;
    line-height: 1.35;
    margin: 12px 0;
    page-break-inside: avoid;
    overflow-x: auto;
}

/* Question Cards */
.qa-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 12px 14px;
    margin-bottom: 12px;
    page-break-inside: avoid;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05);
}

.qa-card-q {
    font-weight: 700;
    color: #1e3a8a;
    font-size: 9.5pt;
    margin-bottom: 6px;
}

.qa-card-short {
    background: #f8fafc;
    border-left: 3px solid #3b82f6;
    padding: 6px 10px;
    margin: 6px 0;
    font-size: 8.8pt;
    color: #334155;
}

.qa-card-detail {
    font-size: 9pt;
    color: #1e293b;
    margin-top: 6px;
}

.qa-card-followup {
    margin-top: 8px;
    padding-top: 8px;
    border-top: 1px dashed #cbd5e1;
    font-size: 8.5pt;
    color: #475569;
}

/* Badges */
.badge {
    display: inline-block;
    font-size: 7.5pt;
    font-weight: 600;
    padding: 2px 7px;
    border-radius: 4px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.badge-green { background: #dcfce7; color: #15803d; border: 1px solid #bbf7d0; }
.badge-blue { background: #dbeafe; color: #1d4ed8; border: 1px solid #bfdbfe; }
.badge-amber { background: #fef3c7; color: #b45309; border: 1px solid #fde68a; }
.badge-red { background: #fee2e2; color: #b91c1c; border: 1px solid #fecaca; }
.badge-purple { background: #f3e8ff; color: #6b21a8; border: 1px solid #e9d5ff; }

/* Page break utilities */
.page-break {
    page-break-after: always;
}

.avoid-break {
    page-break-inside: avoid;
}

/* Section styling */
.section-num {
    color: #3b82f6;
    font-size: 14pt;
    font-weight: 800;
    margin-right: 6px;
}

.stat-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
    margin: 12px 0;
}

.stat-card {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 10px;
    text-align: center;
}

.stat-value {
    font-size: 15pt;
    font-weight: 800;
    color: #1e3a8a;
}

.stat-label {
    font-size: 7.5pt;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    color: #64748b;
    margin-top: 3px;
}
"""
