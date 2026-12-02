from __future__ import annotations

"""Branding, shared page chrome and reusable display components."""
import streamlit as st
import plotly.graph_objects as go
from .translations import t
from .finance import format_inr, loan_summary

CSS="""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Mukta:wght@400;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

:root {
  --bg: #F5F6F1;
  --ink: #0F1B15;
  --muted: #4A554F;
  --line: #E2E5DC;
  --card: #FFFFFF;
  --soft: #EEF0EA;
  --accent: #C6F24E;
  --good: #1F7A4D;
  --warn: #B7791F;
  --bad: #B5523B;
  --tint-good: #E7F4DD;
  --tint-warn: #FDF1DC;
  --tint-bad: #FBE7E2;
  --navy: var(--ink);
  --lime: var(--accent);
  --emerald: var(--good);
  --amber: var(--warn);
  --red: var(--bad);
}

html, body, [class*="css"] {
  font-family: 'Inter', 'Mukta', system-ui, sans-serif;
  color: var(--ink);
  margin: 0;
}

body {
  background: #F5F6F1;
}

/* Page background: soft glow + faint dot grid */
.stApp {
  background:
    radial-gradient(900px 520px at 82% 8%, rgba(198,242,78,.28), transparent 60%),
    radial-gradient(700px 480px at 4% 38%, rgba(31,122,77,.08), transparent 62%),
    radial-gradient(800px 600px at 96% 78%, rgba(198,242,78,.14), transparent 60%),
    #F5F6F1 !important;
  background-attachment: fixed !important;
  color: var(--ink);
}

.stApp::before {
  content: "";
  position: fixed;
  inset: 0;
  pointer-events: none;
  background-image: radial-gradient(rgba(15,27,21,.10) 1px, transparent 1.2px);
  background-size: 22px 22px;
  -webkit-mask-image: linear-gradient(to bottom, #000 0%, rgba(0,0,0,.55) 35%, transparent 70%);
  mask-image: linear-gradient(to bottom, #000 0%, rgba(0,0,0,.55) 35%, transparent 70%);
  z-index: 0;
}

/* Landing page only: moving aurora glow + fine grid spotlight */
.stApp:has(.home-hero-container)::before{
  background-image:linear-gradient(rgba(15,27,21,.055) 1px,transparent 1px),linear-gradient(90deg,rgba(15,27,21,.055) 1px,transparent 1px);
  background-size:56px 56px;
  -webkit-mask-image:radial-gradient(ellipse 75% 60% at 62% 28%,#000 0%,rgba(0,0,0,.45) 45%,transparent 75%),radial-gradient(ellipse 45% 40% at 12% 88%,rgba(0,0,0,.7) 0%,transparent 70%);
  mask-image:radial-gradient(ellipse 75% 60% at 62% 28%,#000 0%,rgba(0,0,0,.45) 45%,transparent 75%),radial-gradient(ellipse 45% 40% at 12% 88%,rgba(0,0,0,.7) 0%,transparent 70%);
}
.stApp:has(.home-hero-container)::after{
  content:"";position:fixed;inset:-15%;pointer-events:none;z-index:0;
  background:
    radial-gradient(38% 34% at 72% 22%,rgba(198,242,78,.42),transparent 70%),
    radial-gradient(30% 30% at 88% 58%,rgba(74,214,140,.22),transparent 70%),
    radial-gradient(36% 32% at 14% 82%,rgba(198,242,78,.34),transparent 70%),
    radial-gradient(28% 26% at 30% 96%,rgba(74,214,140,.18),transparent 70%),
    radial-gradient(26% 24% at 40% 12%,rgba(242,240,140,.20),transparent 70%);
  filter:blur(30px);
  animation:kAurora 24s ease-in-out infinite alternate;
}
@keyframes kAurora{
  0%{transform:translate3d(0,0,0) rotate(0deg) scale(1);}
  50%{transform:translate3d(-4%,3%,0) rotate(6deg) scale(1.06);}
  100%{transform:translate3d(3%,-2%,0) rotate(-4deg) scale(1.02);}
}
@media (prefers-reduced-motion:reduce){.stApp:has(.home-hero-container)::after{animation:none;}}
/* Make ALL Streamlit wrappers transparent */
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
.main,
.block-container,
[data-testid="stHeader"],
[data-testid="stVerticalBlock"],
[data-testid="stMarkdownContainer"] {
  background: transparent !important;
  box-shadow: none !important;
  border: none !important;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
  background: transparent;
  border: none;
  box-shadow: none;
}
div[data-testid="stVerticalBlockBorderWrapper"]:not([style*="border"]) {
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
}

div[data-testid="column"] {
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
}
div[data-testid="column"] > div {
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
}

.block-container {
  position: relative;
  z-index: 1;
  max-width: 1264px !important;
  padding-top: 0 !important;
  padding-left: 32px !important;
  padding-right: 32px !important;
  padding-bottom: 24px !important;
}

div[data-testid="stMarkdownContainer"] > p {
  margin: 0 !important;
}

/* Link overrides */
[data-testid="stMarkdownContainer"] a, [data-testid="stMarkdownContainer"] a:visited {
  color: inherit !important;
  text-decoration: none !important;
}
[data-testid="stMarkdownContainer"] a * {
  text-decoration: none !important;
}

#MainMenu, footer[data-testid="stFooter"], .stApp > footer {
  visibility: hidden !important;
}
.kd-footer {
  visibility: visible !important;
  display: flex !important;
}

header[data-testid="stHeader"] {
  background: transparent !important;
}

[data-testid="stSidebarCollapsedControl"], [data-testid="collapsedControl"] {
  display: none !important;
}

/* Typography */
h1, h2, h3, h4, h5, h6, .sg {
  font-family: 'Space Grotesk', 'Mukta', sans-serif !important;
  color: var(--ink) !important;
  letter-spacing: -0.025em;
}

small, .muted, [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {
  color: var(--muted) !important;
}

/* Header */
div[data-testid="stHorizontalBlock"]:has(.hdr-nav) {
  max-width: 1200px !important;
  margin: 0 auto !important;
  padding: 22px 32px !important;
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
}
div[data-testid="stHorizontalBlock"]:has(.hdr-nav) > div[data-testid="column"] {
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
}
div[data-testid="stHorizontalBlock"]:has(.hdr-nav) [data-testid="stVerticalBlock"] {
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
}

/* Header Logo */
.hdr-logo-wrap div[data-testid="stPageLink"] {
  background: transparent !important;
  border: none !important;
  padding: 0 !important;
  margin: 0 !important;
  box-shadow: none !important;
  width: auto !important;
}
.hdr-logo-wrap div[data-testid="stPageLink"] a,
.hdr-logo-wrap [data-testid="stPageLink-NavLink"] {
  background: transparent !important;
  border: none !important;
  padding: 0 !important;
  margin: 0 !important;
  box-shadow: none !important;
  display: inline-flex !important;
  align-items: center !important;
  gap: 10px !important;
  text-decoration: none !important;
  cursor: pointer !important;
  width: auto !important;
  white-space: nowrap !important;
}
.hdr-logo-wrap div[data-testid="stPageLink"] a::before,
.hdr-logo-wrap [data-testid="stPageLink-NavLink"]::before {
  content: "k" !important;
  display: grid !important;
  place-items: center !important;
  width: 34px !important;
  height: 34px !important;
  border-radius: 10px !important;
  background: #0F1B15 !important;
  color: #C6F24E !important;
  font-family: 'Space Grotesk', sans-serif !important;
  font-size: 20px !important;
  font-weight: 700 !important;
  line-height: 1 !important;
  flex-shrink: 0 !important;
}
.hdr-logo-wrap div[data-testid="stPageLink"] a p,
.hdr-logo-wrap [data-testid="stPageLink-NavLink"] p,
.hdr-logo-wrap div[data-testid="stPageLink"] a span {
  font-family: 'Space Grotesk', sans-serif !important;
  font-size: 20px !important;
  font-weight: 700 !important;
  letter-spacing: -0.02em !important;
  color: #0F1B15 !important;
  white-space: nowrap !important;
  margin: 0 !important;
  padding: 0 !important;
  line-height: 1 !important;
}
.hdr-logo-wrap div[data-testid="stPageLink"] a:hover {
  background: transparent !important;
}

/* Header Nav Menu Links */
div[data-testid="stHorizontalBlock"]:has(.hdr-nav) div[data-testid="stHorizontalBlock"]:has(.hdr-nav-box) {
  display: flex !important;
  flex-direction: row !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 34px !important;
  width: auto !important;
  margin: 0 auto !important;
}
div[data-testid="stHorizontalBlock"]:has(.hdr-nav) div[data-testid="stHorizontalBlock"]:has(.hdr-nav-box) > div[data-testid="column"] {
  width: auto !important;
  min-width: 0 !important;
  flex: 0 0 auto !important;
  padding: 0 !important;
}
.hdr-nav-box {
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  white-space: nowrap !important;
}
.hdr-nav-box div[data-testid="stPageLink"],
.hdr-nav-box div[data-testid="stPageLink"] a,
.hdr-nav-box [data-testid="stPageLink-NavLink"] {
  border: none !important;
  background: transparent !important;
  box-shadow: none !important;
  padding: 0 !important;
  margin: 0 !important;
  font-size: 15px !important;
  font-weight: 500 !important;
  color: #4A554F !important;
  white-space: nowrap !important;
  text-decoration: none !important;
  transition: color 0.15s ease !important;
  width: auto !important;
  cursor: pointer !important;
}
.hdr-nav-box div[data-testid="stPageLink"] a p,
.hdr-nav-box [data-testid="stPageLink-NavLink"] p,
.hdr-nav-box div[data-testid="stPageLink"] a span {
  font-size: 15px !important;
  font-weight: 500 !important;
  color: #4A554F !important;
  white-space: nowrap !important;
  margin: 0 !important;
  padding: 0 !important;
  line-height: 1 !important;
  transition: color 0.15s ease !important;
}
.hdr-nav-box div[data-testid="stPageLink"] a:hover,
.hdr-nav-box [data-testid="stPageLink-NavLink"]:hover,
.hdr-nav-box div[data-testid="stPageLink"] a:hover p,
.hdr-nav-box [data-testid="stPageLink-NavLink"]:hover p {
  color: #0F1B15 !important;
  background: transparent !important;
}
.hdr-link-active div[data-testid="stPageLink"] a,
.hdr-link-active [data-testid="stPageLink-NavLink"],
.hdr-link-active div[data-testid="stPageLink"] a p,
.hdr-link-active [data-testid="stPageLink-NavLink"] p {
  color: #0F1B15 !important;
  font-weight: 600 !important;
  border-bottom: 2px solid #0F1B15 !important;
  padding-bottom: 4px !important;
}
.fallback-nav-link {
  font-size: 15px !important;
  font-weight: 500 !important;
  color: #4A554F !important;
  text-decoration: none !important;
  white-space: nowrap !important;
}
.hdr-link-active .fallback-nav-link {
  color: #0F1B15 !important;
  font-weight: 600 !important;
  border-bottom: 2px solid #0F1B15 !important;
  padding-bottom: 4px !important;
}

/* Footer */
.kd-footer-wrapper {
  border-top: 1px solid #E2E5DC !important;
  max-width: 1200px !important;
  margin: 48px auto 0 !important;
  padding: 24px 32px !important;
  background: transparent !important;
}
.kd-footer-wrapper .footer-left {
  font-size: 13px !important;
  color: #4A554F !important;
}
.kd-footer-wrapper .footer-right {
  display: flex !important;
  justify-content: flex-end !important;
  gap: 16px !important;
}
div[data-testid="stHorizontalBlock"]:has(.footer-right) div[data-testid="stHorizontalBlock"] {
  display: flex !important;
  justify-content: flex-end !important;
  gap: 16px !important;
  width: auto !important;
  margin-left: auto !important;
}
div[data-testid="stHorizontalBlock"]:has(.footer-right) div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {
  width: auto !important;
  flex: 0 0 auto !important;
  padding: 0 !important;
}
.kd-footer-wrapper div[data-testid="stPageLink"],
.kd-footer-wrapper div[data-testid="stPageLink"] a,
.kd-footer-wrapper [data-testid="stPageLink-NavLink"] {
  border: none !important;
  background: transparent !important;
  box-shadow: none !important;
  padding: 0 !important;
  margin: 0 !important;
  font-size: 13px !important;
  color: #4A554F !important;
  white-space: nowrap !important;
  text-decoration: underline !important;
  text-underline-offset: 2px !important;
  width: auto !important;
  cursor: pointer !important;
}
.kd-footer-wrapper div[data-testid="stPageLink"] a p,
.kd-footer-wrapper [data-testid="stPageLink-NavLink"] p,
.kd-footer-wrapper div[data-testid="stPageLink"] a span {
  font-size: 13px !important;
  color: #4A554F !important;
  white-space: nowrap !important;
  margin: 0 !important;
  padding: 0 !important;
  text-decoration: underline !important;
  text-underline-offset: 2px !important;
}
.kd-footer-wrapper div[data-testid="stPageLink"] a:hover,
.kd-footer-wrapper div[data-testid="stPageLink"] a:hover p {
  color: #0F1B15 !important;
  background: transparent !important;
}

/* Header Language pill */
.hdr-lang-wrap {
  display: flex;
  justify-content: flex-end;
  align-items: center;
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
}
.hdr-lang-wrap div[data-testid="stButton"] {
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
  width: auto !important;
}
.hdr-lang-wrap button {
  background: #FFFFFF !important;
  border: 1px solid #E2E5DC !important;
  border-radius: 999px !important;
  padding: 3px !important;
  min-height: 34px !important;
  height: 34px !important;
  width: auto !important;
  min-width: 96px !important;
  box-shadow: none !important;
  cursor: pointer !important;
  white-space: nowrap !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
}
.hdr-lang-wrap button:hover {
  border-color: #CBD0C5 !important;
  background: #FFFFFF !important;
}
.hdr-lang-wrap button p {
  color: #4A554F !important;
  margin: 0 !important;
  padding: 0 4px !important;
  font-size: 13px !important;
  display: flex !important;
  flex-direction: row !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 4px !important;
  white-space: nowrap !important;
}
.hdr-lang-wrap button strong {
  background: #0F1B15 !important;
  color: #FFFFFF !important;
  border-radius: 999px !important;
  padding: 6px 12px !important;
  font-weight: 600 !important;
  font-size: 13px !important;
  display: inline-block !important;
  white-space: nowrap !important;
  line-height: 1 !important;
}

/* Buttons */
button[data-testid="baseButton-primary"] {
  background-color: var(--accent) !important;
  color: var(--ink) !important;
  font-weight: 700 !important;
  font-family: 'Space Grotesk', 'Inter', sans-serif !important;
  border: 1px solid var(--accent) !important;
  border-radius: 14px !important;
  height: 48px !important;
  min-height: 48px !important;
  box-shadow: 0 4px 14px rgba(198, 242, 78, 0.4) !important;
  transition: transform 0.15s ease, box-shadow 0.15s ease !important;
}
button[data-testid="baseButton-primary"]:hover {
  background-color: #BBEB44 !important;
  border-color: #BBEB44 !important;
  transform: translateY(-1px) !important;
  box-shadow: 0 6px 18px rgba(198, 242, 78, 0.5) !important;
}
button[data-testid="baseButton-secondary"] {
  background-color: #FFFFFF !important;
  color: var(--ink) !important;
  font-weight: 600 !important;
  font-family: 'Inter', 'Mukta', sans-serif !important;
  border: 1px solid var(--line) !important;
  border-radius: 14px !important;
  height: 48px !important;
  min-height: 48px !important;
  box-shadow: none !important;
  transition: background 0.15s ease, border-color 0.15s ease !important;
}
button[data-testid="baseButton-secondary"]:hover {
  background-color: #F8F9F6 !important;
  border-color: #CBD0C5 !important;
}

/* Pills / Segmented Controls / Chips */
div[data-testid="stSegmentedControl"] button,
div[data-testid="stPills"] button {
  border-radius: 999px !important;
  border: 1px solid var(--line) !important;
  background-color: #FFFFFF !important;
  color: var(--muted) !important;
  height: 38px !important;
  min-height: 38px !important;
  font-size: 14px !important;
  font-weight: 500 !important;
  padding: 0 16px !important;
  transition: all 0.15s ease !important;
}
div[data-testid="stSegmentedControl"] button:hover,
div[data-testid="stPills"] button:hover {
  border-color: #CBD0C5 !important;
  color: var(--ink) !important;
}
div[data-testid="stSegmentedControl"] button[aria-selected="true"],
div[data-testid="stPills"] button[aria-selected="true"] {
  background-color: #F1F9DF !important;
  border: 2px solid var(--ink) !important;
  color: var(--ink) !important;
  font-weight: 700 !important;
}

/* Results section switcher pill styling: ink pill with white text when selected */
.results-nav-wrapper div[data-testid="stSegmentedControl"] button[aria-selected="true"],
.results-nav-wrapper div[data-testid="stPills"] button[aria-selected="true"] {
  background-color: #0F1B15 !important;
  border: 1px solid #0F1B15 !important;
  color: #FFFFFF !important;
  font-weight: 600 !important;
}

/* Style Streamlit tabs as clean pill rows (ink pill with white text for active) */
div[data-testid="stTabs"] [data-baseweb="tab-list"] {
  gap: 10px !important;
  background-color: transparent !important;
  border-bottom: none !important;
  padding: 4px 0 16px 0 !important;
  overflow-x: auto !important;
}
div[data-testid="stTabs"] [data-baseweb="tab"] {
  border-radius: 999px !important;
  border: 1px solid var(--line) !important;
  background-color: #FFFFFF !important;
  color: var(--muted) !important;
  height: 38px !important;
  min-height: 38px !important;
  font-size: 14px !important;
  font-weight: 500 !important;
  padding: 0 18px !important;
  transition: all 0.15s ease !important;
  white-space: nowrap !important;
}
div[data-testid="stTabs"] [data-baseweb="tab"]:hover {
  border-color: #CBD0C5 !important;
  color: var(--ink) !important;
}
div[data-testid="stTabs"] [data-baseweb="tab"][aria-selected="true"] {
  background-color: #0F1B15 !important;
  border: 1px solid #0F1B15 !important;
  color: #FFFFFF !important;
  font-weight: 600 !important;
}
div[data-testid="stTabs"] [data-baseweb="tab-highlight"],
div[data-testid="stTabs"] [data-baseweb="tab-border"] {
  display: none !important;
}

/* Page Intro block */
.page-intro-block {
  max-width: 1040px;
  margin: 0 auto 28px;
}
.page-intro-eyebrow {
  font-size: 12px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--good);
  margin-bottom: 6px;
}
.page-intro-title {
  font-family: 'Space Grotesk', 'Mukta', sans-serif;
  font-size: 40px;
  font-weight: 700;
  color: var(--ink);
  line-height: 1.15;
  margin: 0 0 8px 0;
}
.page-intro-subtitle {
  font-size: 16px;
  color: #4A554F;
  line-height: 1.5;
  margin: 0;
}

div[data-testid="stVerticalBlock"]:has(> div > [data-testid="stVerticalBlockBorderWrapper"].wizard-card-anchor),
div:has(> .wizard-card-anchor) {
  max-width: 760px !important;
  margin-left: auto !important;
  margin-right: auto !important;
}

.wizard-card-title {
  font-family: 'Space Grotesk', 'Mukta', sans-serif !important;
  font-size: 28px !important;
  font-weight: 700 !important;
  color: var(--ink) !important;
  line-height: 1.25 !important;
  margin: 0 0 6px 0 !important;
}
.wizard-card-hint {
  font-size: 15px !important;
  color: var(--muted) !important;
  line-height: 1.5 !important;
  margin: 0 0 20px 0 !important;
  display: flex !important;
  align-items: center !important;
  gap: 8px !important;
}
/* Where you stand hero card */
.where-you-stand-card {
  background: #FFFFFF !important;
  border: 1px solid var(--line) !important;
  border-radius: 20px !important;
  padding: 28px !important;
  margin-bottom: 24px !important;
  box-shadow: 0 4px 20px rgba(15,27,21,0.04) !important;
}
.where-you-stand-card.good {
  border-left: 6px solid #1F7A4D !important;
}
.where-you-stand-card.almost {
  border-left: 6px solid #B7791F !important;
}
.where-you-stand-card.work {
  border-left: 6px solid #B5523B !important;
}

.eyebrow-label {
  font-size: 12px !important;
  font-weight: 600 !important;
  text-transform: uppercase !important;
  letter-spacing: 0.08em !important;
  color: var(--muted) !important;
  margin-bottom: 6px !important;
}

.where-you-stand-title {
  font-family: 'Space Grotesk', 'Mukta', sans-serif !important;
  font-size: 40px !important;
  font-weight: 700 !important;
  color: var(--ink) !important;
  line-height: 1.15 !important;
  margin: 0 0 16px 0 !important;
}

/* Stat cards in a row */
.stat-box-card {
  background: #FFFFFF !important;
  border: 1px solid var(--line) !important;
  border-radius: 20px !important;
  padding: 20px !important;
  height: 100% !important;
  display: flex !important;
  flex-direction: column !important;
  justify-content: space-between !important;
}

.stat-box-num {
  font-family: 'Space Grotesk', 'Mukta', sans-serif !important;
  font-size: 28px !important;
  font-weight: 700 !important;
  line-height: 1.2 !important;
  margin: 4px 0 6px 0 !important;
}

/* Compare offer card top accents */
.offer-card-a {
  border-top: 4px solid var(--good) !important;
}
.offer-card-b {
  border-top: 4px solid var(--ink) !important;
}
.offer-card-c {
  border-top: 4px solid var(--warn) !important;
}

/* Compare clean table */
.compare-clean-table {
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  border-radius: 16px;
  overflow: hidden;
  border: 1px solid var(--line);
  margin: 16px 0;
  background: #FFFFFF;
}
.compare-clean-table th,
.compare-clean-table td {
  padding: 12px 16px;
  border-bottom: 1px solid var(--line);
  font-size: 14px;
}
.compare-clean-table th {
  background: #F8F9F6;
  font-family: 'Space Grotesk', 'Mukta', sans-serif;
  font-weight: 700;
  color: var(--ink);
  text-align: right;
}
.compare-clean-table th:first-child {
  text-align: left;
}
.compare-clean-table td {
  text-align: right;
  font-family: 'Space Grotesk', 'Inter', monospace;
  color: var(--ink);
}
.compare-clean-table td:first-child {
  text-align: left;
  font-family: 'Inter', 'Mukta', sans-serif;
  font-weight: 600;
  color: var(--muted);
}
.compare-clean-table tr:last-child td {
  border-bottom: none;
}
.compare-clean-table .highlight-col {
  background-color: #F1F9DF !important;
}

/* Safety question row */
.safety-q-card {
  background: #FFFFFF;
  border: 1px solid var(--line);
  border-radius: 16px;
  padding: 16px 20px;
  margin-bottom: 10px;
}

/* Numbered step circle (lime) */
.num-circle-lime {
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: var(--accent);
  color: var(--ink);
  font-family: 'Space Grotesk', sans-serif;
  font-weight: 700;
  display: inline-grid;
  place-items: center;
  font-size: 14px;
  line-height: 1;
  flex-shrink: 0;
}

/* CIBIL scale bar */
.cibil-scale-bar {
  display: flex;
  height: 12px;
  border-radius: 999px;
  overflow: hidden;
  margin: 12px 0 8px;
  width: 100%;
}
.cibil-scale-segment {
  height: 100%;
}
.next-step-banner {
  background: #0F1B15 !important;
  color: #FFFFFF !important;
  border-radius: 20px !important;
  padding: 24px 28px !important;
  margin: 28px 0 !important;
  display: flex !important;
  justify-content: space-between !important;
  align-items: center !important;
  flex-wrap: wrap !important;
  gap: 16px !important;
}

/* Lender row */
.lender-row-item {
  background: #FFFFFF;
  border: 1px solid var(--line);
  border-radius: 14px;
  padding: 14px 18px;
  margin-bottom: 8px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  transition: border-color 0.15s ease;
}
.lender-row-item:hover {
  border-color: #CBD0C5;
}

/* Number input clean label */
.clean-num-input div[data-testid="stWidgetLabel"] label p {
  font-size: 14px !important;
  font-weight: 600 !important;
  color: var(--ink) !important;
}

/* Cards & Containers */
div[data-testid="stVerticalBlockBorderWrapper"][style*="border"], .feature-card, .step-card, .panel, .result-card, .case-card {
  background: #FFFFFF !important;
  border: 1px solid #E2E5DC !important;
  border-radius: 20px !important;
  padding: 24px 28px !important;
}
a.card {
  transition: transform .15s, box-shadow .15s;
}
a.card:hover {
  transform: translateY(-3px);
  box-shadow: 0 14px 30px -18px rgba(15,27,21,.4);
}

/* Progress bars */
div[data-testid="stProgress"] > div {
  background-color: #E9ECE4 !important;
  border-radius: 999px !important;
  overflow: hidden !important;
}
div[data-testid="stProgress"] > div > div {
  background-color: var(--good) !important;
  border-radius: 999px !important;
}
div[data-testid="stProgress"] > div > div > div {
  background-color: var(--good) !important;
}

/* Sliders */
.stSlider [data-testid="stSliderThumbValue"],.stSlider [data-testid="stSliderTickBarMin"],.stSlider [data-testid="stSliderTickBarMax"]{display:none!important}
.stSlider:has([aria-label*="Repayment"]) [data-testid="stSliderTickBarMin"],.stSlider:has([aria-label*="Repayment"]) [data-testid="stSliderTickBarMax"],.stSlider:has([aria-label*="Repayment"]) [data-testid="stSliderThumbValue"],.stSlider:has([aria-label*="अवधि"]) [data-testid="stSliderTickBarMin"],.stSlider:has([aria-label*="अवधि"]) [data-testid="stSliderTickBarMax"],.stSlider:has([aria-label*="अवधि"]) [data-testid="stSliderThumbValue"],.stSlider:has([aria-valuetext*="month"]) [data-testid="stSliderTickBarMin"],.stSlider:has([aria-valuetext*="month"]) [data-testid="stSliderTickBarMax"],.stSlider:has([aria-valuetext*="month"]) [data-testid="stSliderThumbValue"],.stSlider:has([aria-valuetext*="महीने"]) [data-testid="stSliderTickBarMin"],.stSlider:has([aria-valuetext*="महीने"]) [data-testid="stSliderTickBarMax"],.stSlider:has([aria-valuetext*="महीने"]) [data-testid="stSliderThumbValue"]{display:block!important}

/* Responsive */
@media (max-width: 640px) {
  div[data-testid="stHorizontalBlock"]:has(.hdr-nav) {
    flex-wrap: wrap !important;
    padding: 16px 20px !important;
    gap: 12px 0 !important;
  }
  div[data-testid="stHorizontalBlock"]:has(.hdr-nav) > div[data-testid="column"]:nth-child(1) {
    order: 1 !important;
    width: 50% !important;
    flex: 0 0 50% !important;
  }
  div[data-testid="stHorizontalBlock"]:has(.hdr-nav) > div[data-testid="column"]:nth-child(3) {
    order: 2 !important;
    width: 50% !important;
    flex: 0 0 50% !important;
  }
  div[data-testid="stHorizontalBlock"]:has(.hdr-nav) > div[data-testid="column"]:nth-child(2) {
    order: 3 !important;
    width: 100% !important;
    flex: 0 0 100% !important;
    margin-top: 8px !important;
  }
  div[data-testid="stHorizontalBlock"]:has(.hdr-nav) div[data-testid="stHorizontalBlock"]:has(.hdr-nav-box),
  .hdr-nav {
    justify-content: flex-start !important;
    gap: 20px !important;
    overflow-x: auto !important;
    padding-bottom: 4px !important;
    -webkit-overflow-scrolling: touch !important;
  }
}

div[data-testid="stVerticalBlockBorderWrapper"]:not(.st-emotion-cache-0){background:#FFFFFF !important;border:1px solid #E2E5DC !important;border-radius:20px !important;padding:24px 28px !important;}
div[data-testid="stHorizontalBlock"]:has(.hdr-nav){width:100% !important;}
div[data-testid="stHorizontalBlock"]:has(.hdr-nav) > div{min-width:0 !important;}
div[data-testid="stHorizontalBlock"]:has(.hdr-nav) *{white-space:nowrap !important;}

button[data-testid="stBaseButton-pills"], button[data-testid="stBaseButton-pillsActive"]{height:38px !important;min-height:38px !important;padding:0 16px !important;border-radius:999px !important;display:inline-flex !important;align-items:center !important;justify-content:center !important;background:#FFFFFF !important;border:1px solid #E2E5DC !important;box-shadow:none !important;color:#0F1B15 !important;}
button[data-testid="stBaseButton-pills"]:hover{border-color:#B9C0B5 !important;background:#FAFBF7 !important;}
button[data-testid="stBaseButton-pillsActive"]{background:#F1F9DF !important;border:2px solid #0F1B15 !important;font-weight:600 !important;}
button[data-testid="stBaseButton-pills"] p, button[data-testid="stBaseButton-pillsActive"] p, button[data-testid="stBaseButton-pills"] [data-testid="stMarkdownContainer"], button[data-testid="stBaseButton-pillsActive"] [data-testid="stMarkdownContainer"]{margin:0 !important;padding:0 !important;line-height:1 !important;font-size:14px !important;color:#0F1B15 !important;text-decoration:none !important;display:flex !important;align-items:center !important;}
button[data-testid="stBaseButton-pillsActive"] p{font-weight:600 !important;}
button[data-testid="stBaseButton-primary"], button[data-testid="stBaseButton-primary"] p{color:#0F1B15 !important;}

/* --- header (page links) --- */
div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) a[data-testid="stPageLink-NavLink"]{background:transparent !important;padding:0 !important;border:none !important;box-shadow:none !important;border-radius:0 !important;white-space:nowrap !important;}
div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) a[data-testid="stPageLink-NavLink"] p{font-size:15px !important;font-weight:500 !important;color:#4A554F !important;white-space:nowrap !important;}
div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) a[data-testid="stPageLink-NavLink"]:hover p{color:#0F1B15 !important;}
div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) > div:nth-child(2) div[data-testid="stHorizontalBlock"]{flex-wrap:nowrap !important;justify-content:center !important;gap:34px !important;width:auto !important;}
div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) > div:nth-child(2) div[data-testid="stHorizontalBlock"] > div,
div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) > div:nth-child(2) div[data-testid="stHorizontalBlock"] > div *{flex:0 0 auto !important;width:auto !important;min-width:0 !important;}
div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) > div:first-child a[data-testid="stPageLink-NavLink"] p{font-family:'Space Grotesk',sans-serif !important;font-size:20px !important;font-weight:700 !important;color:#0F1B15 !important;}
div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) > div:first-child a[data-testid="stPageLink-NavLink"]::before{content:"k";width:34px;height:34px;border-radius:10px;background:#0F1B15;color:#C6F24E;display:grid;place-items:center;font:700 20px 'Space Grotesk',sans-serif;margin-right:10px;flex-shrink:0;}

/* --- top-level rows must be full width (stops the hero shrinking) --- */
.block-container > div[data-testid="stVerticalBlockBorderWrapper"] > div > div[data-testid="stVerticalBlock"] > div[data-testid="stHorizontalBlock"]{width:100% !important;}

/* --- home: green button + "See an example" --- */
a[data-testid="stPageLink-NavLink"][href="Check_Eligibility"]{background:#C6F24E !important;border-radius:14px !important;padding:16px 28px !important;box-shadow:0 10px 24px -12px rgba(90,120,10,.55) !important;display:inline-flex !important;width:auto !important;}
a[data-testid="stPageLink-NavLink"][href="Check_Eligibility"] p{color:#0F1B15 !important;font-weight:700 !important;font-size:17px !important;}
a[data-testid="stPageLink-NavLink"][href="Check_Eligibility"]:hover{background:#B8E63A !important;}
[data-testid="stPageLink"]:has(a[href="Check_Eligibility"]){width:auto !important;}
[data-testid="stPageLink"]:has(a[href="Sample_Cases"]){display:inline-flex !important;width:auto !important;}
a[data-testid="stPageLink-NavLink"][href="Sample_Cases"]{background:transparent !important;padding:4px 0 !important;border-bottom:1px solid #0F1B15 !important;border-radius:0 !important;display:inline-flex !important;width:fit-content !important;}
a[data-testid="stPageLink-NavLink"][href="Sample_Cases"] p{color:#0F1B15 !important;font-weight:600 !important;font-size:15px !important;}

/* --- home: "Already have an offer?" text links --- */
[class*="st-key-btn_tools_"] button{background:transparent !important;border:none !important;box-shadow:none !important;padding:0 !important;min-height:0 !important;}
[class*="st-key-btn_tools_"] button p{font-size:15px !important;font-weight:600 !important;color:#0F1B15 !important;white-space:nowrap !important;}
[class*="st-key-btn_tools_"] button:hover p{text-decoration:underline !important;}
div[data-testid="stHorizontalBlock"]:has([class*="st-key-btn_tools_"]):not(:has(div[data-testid="stHorizontalBlock"])){flex-wrap:wrap !important;gap:6px 18px !important;align-items:center !important;}
div[data-testid="stHorizontalBlock"]:has([class*="st-key-btn_tools_"]):not(:has(div[data-testid="stHorizontalBlock"])) > div,
div[data-testid="stHorizontalBlock"]:has([class*="st-key-btn_tools_"]):not(:has(div[data-testid="stHorizontalBlock"])) > div *{flex:0 0 auto !important;width:auto !important;min-width:0 !important;}

/* --- footer links --- */
a[data-testid="stPageLink-NavLink"][href="Model_Insights"], a[data-testid="stPageLink-NavLink"][href="About"]{background:transparent !important;padding:0 !important;}
a[data-testid="stPageLink-NavLink"][href="Model_Insights"] p, a[data-testid="stPageLink-NavLink"][href="About"] p{font-size:13px !important;color:#4A554F !important;text-decoration:underline !important;}

/* --- no sideways scroll --- */
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"]{overflow-x:hidden !important;}
/* ---------- Polished input boxes & dropdowns ---------- */
[data-testid="stWidgetLabel"] p{font-size:13.5px !important;font-weight:600 !important;color:#26332C !important;}
[data-testid="stNumberInputContainer"],
[data-testid="stSelectbox"] [data-baseweb="select"] > div,
[data-testid="stTextInput"] [data-baseweb="input"]{
  background:#FFFFFF !important;border:1.5px solid #DCE0D6 !important;border-radius:12px !important;
  min-height:48px !important;box-shadow:0 1px 2px rgba(15,27,21,.05) !important;
  transition:border-color .15s ease, box-shadow .15s ease !important;}
[data-testid="stNumberInputContainer"]:hover,
[data-testid="stSelectbox"] [data-baseweb="select"] > div:hover,
[data-testid="stTextInput"] [data-baseweb="input"]:hover{border-color:#AEB6A8 !important;}
[data-testid="stNumberInputContainer"]:focus-within,
[data-testid="stSelectbox"] [data-baseweb="select"] > div:focus-within,
[data-testid="stTextInput"] [data-baseweb="input"]:focus-within{
  border-color:#0F1B15 !important;box-shadow:0 0 0 3px rgba(198,242,78,.55) !important;}
[data-testid="stNumberInputContainer"] [data-baseweb="input"],
[data-testid="stNumberInputContainer"] [data-baseweb="base-input"],
[data-testid="stTextInput"] [data-baseweb="base-input"]{background:transparent !important;border:none !important;box-shadow:none !important;}
[data-testid="stNumberInputField"], [data-testid="stTextInput"] input{
  font-size:15px !important;font-weight:600 !important;color:#0F1B15 !important;padding-left:14px !important;}
[data-testid="stNumberInputField"]::placeholder{color:#8A938C !important;font-weight:500 !important;}
[data-testid="stSelectbox"] [data-baseweb="select"] > div > div:first-child{font-size:15px !important;font-weight:600 !important;color:#0F1B15 !important;padding-left:6px;}
[data-testid="stSelectbox"] [data-baseweb="select"] > div{align-items:center !important;}
[data-testid="stSelectbox"] svg{color:#4A554F !important;}
/* + / - buttons */
[data-testid="stNumberInputStepDown"],[data-testid="stNumberInputStepUp"]{
  width:32px !important;height:32px !important;margin:0 3px !important;border-radius:9px !important;
  background:#F2F4EE !important;border:none !important;color:#0F1B15 !important;align-self:center !important;}
[data-testid="stNumberInputStepUp"]{margin-right:7px !important;}
[data-testid="stNumberInputStepDown"]:hover:not(:disabled),[data-testid="stNumberInputStepUp"]:hover:not(:disabled){background:#C6F24E !important;}
[data-testid="stNumberInputStepDown"]:disabled,[data-testid="stNumberInputStepUp"]:disabled{opacity:.35 !important;}
/* dropdown list */
[data-baseweb="popover"] > div,[data-baseweb="popover"] [data-baseweb="menu"],[data-baseweb="popover"] ul{border-radius:12px !important;background:#FFFFFF !important;}
[data-baseweb="popover"] > div{border:1px solid #E2E5DC !important;box-shadow:0 12px 32px rgba(15,27,21,.12) !important;overflow:hidden !important;margin-top:4px !important;}
[data-baseweb="popover"] ul{padding:6px !important;}
[data-baseweb="popover"] li[role="option"]{background:#FFFFFF !important;border-radius:8px !important;font-size:14.5px !important;color:#0F1B15 !important;}
[data-baseweb="popover"] li[role="option"]:hover,[data-baseweb="popover"] li[aria-selected="true"]{background:#F1F9DF !important;}
/* ---------- New look: header ---------- */
div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) > div:nth-child(2) div[data-testid="stHorizontalBlock"]{gap:6px !important;}
div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) > div:nth-child(2) a[data-testid="stPageLink-NavLink"]{padding:8px 14px !important;border-radius:10px !important;}
div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) > div:nth-child(2) a[data-testid="stPageLink-NavLink"]:hover{background:rgba(15,27,21,.04) !important;}
div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) > div:nth-child(2) a[data-testid="stPageLink-NavLink"] p{font-size:14.5px !important;font-weight:600 !important;}
div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) > div:first-child a[data-testid="stPageLink-NavLink"] p{font-weight:800 !important;letter-spacing:-.5px !important;}
div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) > div:last-child div[data-testid="stHorizontalBlock"]{justify-content:flex-end !important;flex-wrap:nowrap !important;gap:10px !important;}
div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) > div:last-child div[data-testid="stHorizontalBlock"] > div{flex:0 0 auto !important;width:auto !important;min-width:0 !important;}
div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) div[data-testid="stColumn"]:has(.hdr-cta-marker) a[data-testid="stPageLink-NavLink"]{background:#0F1B15 !important;border-radius:12px !important;padding:10px 18px !important;box-shadow:none !important;}
div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) div[data-testid="stColumn"]:has(.hdr-cta-marker) a[data-testid="stPageLink-NavLink"] p{color:#FFFFFF !important;font-weight:700 !important;font-size:14px !important;}
div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) div[data-testid="stColumn"]:has(.hdr-cta-marker) a[data-testid="stPageLink-NavLink"]:hover{background:#1D3326 !important;}
.hdr-cta-marker{display:none}
@media (max-width:640px){
 div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap){flex-wrap:wrap !important;row-gap:6px !important;}
 div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) > div:first-child{flex:1 1 auto !important;width:auto !important;min-width:0 !important;order:1;}
 div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) > div:last-child{flex:0 0 auto !important;width:auto !important;min-width:0 !important;order:2;}
 div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) > div:nth-child(2){flex:1 1 100% !important;width:100% !important;order:3;overflow-x:auto;scrollbar-width:none;}
 div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) > div:nth-child(2) div[data-testid="stHorizontalBlock"]{justify-content:flex-start !important;flex-wrap:nowrap !important;}
 div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) > div:last-child div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"]:has(.hdr-cta-marker){display:none !important;}
}
div[data-testid="stColumn"]:has(> div a[href="Model_Insights"]),div[data-testid="stColumn"]:has(> div a[href="About"]){width:max-content !important;min-width:max-content !important;flex:0 0 auto !important;}
div[data-testid="stColumn"]:has(> div a[href="Model_Insights"]) *,div[data-testid="stColumn"]:has(> div a[href="About"]) *{width:max-content !important;max-width:none !important;}
/* ---------- New look: Check card with dark step sidebar ---------- */
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side){gap:0 !important;background:#FFFFFF;border-radius:24px;overflow:hidden;box-shadow:0 1px 2px rgba(15,27,21,.06),0 16px 48px rgba(15,27,21,.10);align-items:stretch !important;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:first-child{background:#0F1B15;padding:34px 30px !important;position:relative;overflow:hidden;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:first-child::after{content:"";position:absolute;left:-60px;bottom:-80px;width:260px;height:260px;border-radius:50%;background:radial-gradient(circle,rgba(198,242,78,.28),transparent 65%);pointer-events:none;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:last-child{padding:38px 48px 36px !important;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:last-child div[data-testid="stVerticalBlockBorderWrapper"]{background:transparent !important;border:none !important;padding:0 !important;box-shadow:none !important;}
/* ---------- Compact Check page: menu + whole card fit on one laptop screen ---------- */
.stMain:has(.wizard-side) div[data-testid="stHorizontalBlock"]:has(.hdr-nav){padding-top:0 !important;padding-bottom:4px !important;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:first-child{padding:28px 28px !important;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:last-child{padding:24px 44px 22px !important;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:last-child div[data-testid="stVerticalBlock"]{gap:10px !important;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) .wizard-card-title{font-size:26px !important;margin:6px 0 8px !important;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) .wizard-card-hint{font-size:14px !important;margin:0 0 12px !important;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) .ws-pill{margin-bottom:2px;}
.ws-steps{margin-top:20px !important;}
.ws-steps li{padding:8px 0;}
.ws-why{margin-top:22px;}
/* ---------- Result sections: tabs + clear heading ---------- */
[class*="st-key-res_head_"]{gap:2px !important;margin:4px 0 12px;}
[class*="st-key-res_head_"] button[data-testid="stBaseButton-tertiary"]{padding:0 !important;min-height:0 !important;background:transparent !important;border:none !important;}
[class*="st-key-res_head_"] button[data-testid="stBaseButton-tertiary"] p{color:#1F7A4D !important;font-weight:700 !important;font-size:14px !important;font-family:'Plus Jakarta Sans','Mukta',sans-serif !important;}
[class*="st-key-res_head_"] [data-testid="stMarkdown"],[class*="st-key-res_head_"] [data-testid="stMarkdownContainer"]{margin-bottom:0 !important;}
.res-sec-title{font-family:'Plus Jakarta Sans','Mukta',sans-serif !important;font-size:30px;font-weight:800;letter-spacing:-1px;color:#0F1B15;margin-top:10px;line-height:1.15;}
.res-sec-sub{font-family:'Plus Jakarta Sans','Mukta',sans-serif !important;font-size:14.5px;color:#6B766F;margin:6px 0 18px;}
.stMain:has(.st-key-res_nav) .block-container :is(p,li,label,span,button,div,a,b,em,small,strong):not([data-testid="stIconMaterial"]):not([class*="material"]):not(.ra-track *){font-family:'Plus Jakarta Sans','Mukta',sans-serif !important;}
.stMain:has(.st-key-res_nav) .block-container button[data-testid="stBaseButton-primary"]{background:#0F1B15 !important;border-color:#0F1B15 !important;border-radius:999px !important;box-shadow:none !important;}
.stMain:has(.st-key-res_nav) .block-container button[data-testid="stBaseButton-primary"] p{color:#FFFFFF !important;font-weight:700 !important;}
.stMain:has(.st-key-res_nav) .block-container button[data-testid="stBaseButton-secondary"]{border-radius:999px !important;}
/* ---------- Result tabs + lender rows: polish ---------- */
.st-key-res_nav{margin:4px 0 16px;}
.st-key-res_nav [data-testid="stButtonGroup"]{width:auto !important;background:transparent !important;border:none !important;padding:0 !important;box-shadow:none !important;}
.st-key-res_nav [data-testid="stButtonGroup"] > div{gap:0 !important;flex-wrap:wrap;counter-reset:resstep;align-items:center;}
.stMain .block-container .st-key-res_nav button{counter-increment:resstep;background:transparent !important;border:none !important;outline:none !important;border-radius:999px !important;padding:7px 16px 7px 7px !important;min-height:0 !important;box-shadow:none !important;margin:0 34px 0 0 !important;position:relative;display:inline-flex !important;align-items:center !important;gap:10px;}
.stMain .block-container .st-key-res_nav button:last-child{margin-right:0 !important;}
.stMain .block-container .st-key-res_nav button::before{content:counter(resstep);width:26px;height:26px;border-radius:50%;border:1.5px solid #C9CFC8;display:grid;place-items:center;font:800 12px 'Plus Jakarta Sans',sans-serif;color:#6B766F;background:#FFFFFF;flex:none;}
.stMain .block-container .st-key-res_nav button:not(:last-child)::after{content:"";position:absolute;right:-28px;top:50%;width:22px;height:1.5px;background:#D5DAD3;}
.stMain .block-container .st-key-res_nav button:has(~ button[data-testid="stBaseButton-pillsActive"])::before{content:"✓";background:#1F7A4D;border-color:#1F7A4D;color:#FFFFFF;}
.st-key-res_nav button p{font-family:'Plus Jakarta Sans','Mukta',sans-serif !important;font-size:14px !important;font-weight:600 !important;color:#6B766F !important;}
.stMain .block-container .st-key-res_nav button:hover p{color:#0F1B15 !important;}
.stMain .block-container .st-key-res_nav button[data-testid="stBaseButton-pillsActive"]{background:#0F1B15 !important;}
.stMain .block-container .st-key-res_nav button[data-testid="stBaseButton-pillsActive"]::before{background:#C6F24E;border-color:#C6F24E;color:#0F1B15;}
.stMain .block-container .st-key-res_nav button[data-testid="stBaseButton-pillsActive"] p{color:#FFFFFF !important;font-weight:700 !important;}
.st-key-res_nav button [data-testid="stMarkdownContainer"]{margin:0 !important;line-height:1 !important;}
.st-key-sv_filter{margin:4px 0 14px;}
.st-key-sv_filter [data-testid="stButtonGroup"]{width:100% !important;}
.st-key-sv_filter [data-testid="stButtonGroup"] > div{display:flex !important;width:100% !important;max-width:none !important;gap:6px !important;background:#FFFFFF;border-radius:18px;padding:6px;box-shadow:0 1px 2px rgba(15,27,21,.06),0 8px 24px rgba(15,27,21,.06);}
.stMain .block-container .st-key-sv_filter [data-testid="stButtonGroup"] button{flex:1 1 auto !important;min-width:fit-content !important;max-width:none !important;justify-content:flex-start !important;flex-direction:row !important;border:none !important;border-radius:13px !important;background:transparent !important;min-height:52px;padding:0 14px !important;margin:0 !important;gap:9px;display:inline-flex !important;align-items:center !important;box-shadow:none !important;}
.stMain .block-container .st-key-sv_filter [data-testid="stButtonGroup"] button:hover{background:#F4F5F0 !important;}
.st-key-sv_filter [data-testid="stButtonGroup"] button::after{display:none !important;content:none !important;}
.st-key-sv_filter [data-testid="stButtonGroup"] button::before{content:"";width:9px;height:9px;border-radius:50%;flex:none;}
.st-key-sv_filter [data-testid="stButtonGroup"] button:nth-child(1)::before{display:none;}
.st-key-sv_filter [data-testid="stButtonGroup"] button:nth-child(2)::before{background:#4AD68C;}
.st-key-sv_filter [data-testid="stButtonGroup"] button:nth-child(3)::before{background:#F2B544;}
.st-key-sv_filter [data-testid="stButtonGroup"] button:nth-child(4)::before{background:#E8675B;}
.st-key-sv_filter [data-testid="stButtonGroup"] button:nth-child(5)::before{background:#B4BCB6;}
.st-key-sv_filter [data-testid="stButtonGroup"] button p,.st-key-sv_filter [data-testid="stButtonGroup"] button [data-testid="stMarkdownContainer"]{margin:0 !important;line-height:1.1 !important;width:auto !important;flex:none !important;overflow:visible !important;}
.st-key-sv_filter [data-testid="stButtonGroup"] button p{font-family:'Plus Jakarta Sans','Mukta',sans-serif !important;font-size:13.5px !important;font-weight:500 !important;color:#4A554F !important;white-space:nowrap;}
.st-key-sv_filter [data-testid="stButtonGroup"] button p strong{font-size:20px !important;font-weight:800 !important;color:#0F1B15 !important;margin-right:2px;}
.stMain .block-container .st-key-sv_filter [data-testid="stButtonGroup"] button[data-testid="stBaseButton-segmented_controlActive"]{background:#0F1B15 !important;}
.st-key-sv_filter [data-testid="stButtonGroup"] button[data-testid="stBaseButton-segmented_controlActive"] p{color:#C9D3CC !important;}
.st-key-sv_filter [data-testid="stButtonGroup"] button[data-testid="stBaseButton-segmented_controlActive"] p strong{color:#FFFFFF !important;}
@media (max-width:760px){.st-key-sv_filter [data-testid="stButtonGroup"] > div{flex-wrap:wrap !important;}.stMain .block-container .st-key-sv_filter [data-testid="stButtonGroup"] button{flex:1 1 40% !important;}.stMain .block-container .st-key-res_nav button{margin-right:10px !important;}.stMain .block-container .st-key-res_nav button::after{display:none;}}
.st-key-sv_banks{padding:6px 10px !important;}
.st-key-sv_banks [class*="st-key-lend_"]{gap:0 !important;box-shadow:0 1px 0 #EEF0EA;}
.sv-group{font-family:'Plus Jakarta Sans','Mukta',sans-serif !important;display:flex;align-items:center;gap:8px;font-size:11.5px;font-weight:800;letter-spacing:.12em;color:#6B766F;padding:16px 14px 6px;}
.sv-group i{width:8px;height:8px;border-radius:50%;}
.sv-group i.g{background:#4AD68C;}.sv-group i.a{background:#F2B544;}.sv-group i.r{background:#E8675B;}.sv-group i.n{background:#B4BCB6;}
.st-key-sv_banks [class*="st-key-lend_"] [data-testid="stExpander"] details{border:none !important;background:transparent !important;border-radius:14px !important;}
.st-key-sv_banks [class*="st-key-lend_"] [data-testid="stExpander"] summary{padding:15px 14px !important;border-radius:14px !important;}
.st-key-sv_banks [class*="st-key-lend_"] [data-testid="stExpander"] summary:hover{background:#F7F8F4 !important;}
.st-key-sv_banks [class*="st-key-lend_"] [data-testid="stExpander"] details[open] summary{background:#F7F8F4 !important;}
.st-key-sv_banks [class*="st-key-lend_"] summary p{font-family:'Plus Jakarta Sans','Mukta',sans-serif !important;font-weight:500 !important;font-size:14.5px !important;color:#4A554F !important;}
.st-key-sv_banks [class*="st-key-lend_"] summary p strong{color:#0F1B15 !important;font-weight:800 !important;}
.st-key-sv_banks [class*="st-key-lend_"] summary [data-testid="stMarkdownContainer"]{display:flex;align-items:center;}
.st-key-sv_banks [class*="st-key-lend_"] summary [data-testid="stMarkdownContainer"]::before{content:"";width:10px;height:10px;border-radius:50%;margin-right:12px;flex:none;background:#B4BCB6;}
.st-key-sv_banks [class*="st-key-lend_meets"] summary [data-testid="stMarkdownContainer"]::before{background:#4AD68C;box-shadow:0 0 0 4px rgba(74,214,140,.18);}
.st-key-sv_banks [class*="st-key-lend_close"] summary [data-testid="stMarkdownContainer"]::before{background:#F2B544;box-shadow:0 0 0 4px rgba(242,181,68,.18);}
.st-key-sv_banks [class*="st-key-lend_not_yet"] summary [data-testid="stMarkdownContainer"]::before{background:#E8675B;box-shadow:0 0 0 4px rgba(232,103,91,.18);}
.st-key-sv_banks [class*="st-key-lend_"] [data-testid="stExpanderDetails"]{padding:4px 14px 16px !important;}
/* ---------- Result sections: cards ---------- */
.sv-card{margin-top:16px !important;}
.st-key-sv_plan,.st-key-sv_save_more{margin-bottom:2px;}
.stMain:has(.st-key-res_nav) [class*="st-key-btn_next_"] button{background:#FFFFFF !important;border:1px solid #E2E5DC !important;border-radius:999px !important;min-height:48px;box-shadow:0 1px 2px rgba(15,27,21,.05) !important;margin-top:10px;}
.stMain:has(.st-key-res_nav) [class*="st-key-btn_next_"] button p{color:#0F1B15 !important;font-weight:700 !important;}
.stMain:has(.st-key-res_nav) [class*="st-key-btn_next_"] button:hover{border-color:#0F1B15 !important;}
.sv-counts{margin-top:14px !important;display:flex;flex-wrap:wrap;gap:8px 22px;background:#FFFFFF;border-radius:16px;padding:14px 18px;box-shadow:0 1px 2px rgba(15,27,21,.06),0 8px 24px rgba(15,27,21,.06);font-size:14px;color:#4A554F;margin-bottom:6px;}
.sv-counts span{display:flex;align-items:center;gap:7px;}.sv-counts b{color:#0F1B15;}
.sv-counts i{width:9px;height:9px;border-radius:50%;}
.sv-counts i.g{background:#4AD68C;}.sv-counts i.a{background:#F2B544;}.sv-counts i.r{background:#E8675B;}.sv-counts i.n{background:#B4BCB6;}
.st-key-sv_banks{background:#FFFFFF !important;border-radius:20px !important;padding:8px 18px !important;box-shadow:0 1px 2px rgba(15,27,21,.06),0 12px 36px rgba(15,27,21,.08) !important;gap:0 !important;box-sizing:border-box !important;}
.st-key-sv_banks [data-testid="stElementContainer"],.st-key-sv_banks [data-testid="stElementContainer"] > div{width:100% !important;}
.sv-why{font-size:13px;color:#9A6200;background:#FFFBF1;border:1px dashed #E8C98A;border-radius:10px;padding:8px 12px;margin-bottom:10px;}
.sv-note{font-size:12.5px;color:#854D0E;background:#FEF3C7;border-radius:8px;padding:6px 10px;margin-bottom:8px;}
.sv-fee{font-size:13px;color:#4A554F;margin-bottom:8px;}
.sv-rules{border:1px solid #EEF0EA;border-radius:12px;overflow:hidden;}
.sv-rule{display:grid;grid-template-columns:22px 1fr auto;gap:10px;align-items:start;padding:10px 12px;border-top:1px solid #EEF0EA;font-size:13px;}
.sv-rule:first-child{border-top:none;}
.sv-rule b{color:#0F1B15;}.sv-rule p{margin:2px 0 0 !important;color:#4A554F;font-size:12.5px;}
.sv-rule .rel{font-size:11px;color:#6B766F;background:#F1F3EE;border-radius:6px;padding:2px 7px;white-space:nowrap;}
.sv-rule-note{font-size:11.5px;color:#6B766F;margin-top:3px;}
.sv-links{display:flex;gap:16px;align-items:center;flex-wrap:wrap;margin:10px 0 6px;font-size:12.5px;color:#6B766F;}
.sv-links a{color:#1F7A4D !important;font-weight:700;text-decoration:none !important;}
.sv-disclaimer{font-size:12px;color:#6B766F;line-height:1.5;margin:12px 4px 4px;}
.st-key-sv_topfix{background:#0F1B15 !important;border-radius:22px !important;padding:24px 28px !important;position:relative;overflow:hidden;gap:0 !important;box-sizing:border-box !important;}
.st-key-sv_topfix::after{content:"";position:absolute;right:-90px;top:-120px;width:320px;height:320px;border-radius:50%;background:radial-gradient(circle,rgba(198,242,78,.2),transparent 65%);pointer-events:none;}
.st-key-sv_topfix [data-testid="stElementContainer"],.st-key-sv_topfix [data-testid="stElementContainer"] > div,.st-key-sv_topfix [data-testid="stHorizontalBlock"]{width:100% !important;}
.st-key-sv_topfix [data-testid="stMarkdown"],.st-key-sv_topfix [data-testid="stMarkdownContainer"]{margin-bottom:0 !important;}
.sv-top-text{font-family:'Plus Jakarta Sans','Mukta',sans-serif !important;font-size:24px;font-weight:800;letter-spacing:-.6px;color:#FFFFFF;margin:8px 0 6px;line-height:1.2;}
.sv-top-note{font-size:13.5px;color:#C6F24E;margin-bottom:16px;}
.st-key-sv_topfix [data-testid="stHorizontalBlock"]{position:relative;z-index:1;}
.stMain .block-container .st-key-sv_topfix button[data-testid="stBaseButton-primary"]{background:#C6F24E !important;border:none !important;border-radius:999px !important;min-height:44px;}
.stMain .block-container .st-key-sv_topfix button[data-testid="stBaseButton-primary"] p{color:#0F1B15 !important;font-weight:800 !important;}
.sv-card{margin-top:14px;}
.sv-card-h{font-family:'Plus Jakarta Sans','Mukta',sans-serif !important;font-size:18px;font-weight:800;letter-spacing:-.3px;color:#0F1B15;}
.sv-card-sub{font-size:13px;color:#6B766F;margin:4px 0 12px;}
.sv-allgood{display:flex;gap:12px;align-items:center;background:#E6F4EC;color:#1F7A4D;border-radius:16px;padding:16px 18px;font-size:14.5px;font-weight:600;}
.sv-allgood b{width:28px;height:28px;border-radius:50%;background:#1F7A4D;color:#fff;display:grid;place-items:center;flex:none;}
.st-key-sv_plan,.st-key-sv_save_share,.st-key-sv_save_more{background:#FFFFFF !important;border-radius:22px !important;padding:24px 28px !important;box-shadow:0 1px 2px rgba(15,27,21,.06),0 12px 36px rgba(15,27,21,.08) !important;box-sizing:border-box !important;}
:is(.st-key-sv_plan,.st-key-sv_save_share,.st-key-sv_save_more) [data-testid="stElementContainer"],:is(.st-key-sv_plan,.st-key-sv_save_share,.st-key-sv_save_more) [data-testid="stElementContainer"] > div,:is(.st-key-sv_plan,.st-key-sv_save_share,.st-key-sv_save_more) > [data-testid="stHorizontalBlock"]{width:100% !important;max-width:100% !important;}
:is(.st-key-sv_plan,.st-key-sv_save_share,.st-key-sv_save_more) [data-testid="stMarkdown"],:is(.st-key-sv_plan,.st-key-sv_save_share,.st-key-sv_save_more) [data-testid="stMarkdownContainer"]{margin-bottom:0 !important;}
.st-key-sv_save_more{margin-top:6px;}
.st-key-sv_plan button[data-testid="stBaseButton-tertiary"] p{color:#1F7A4D !important;font-weight:700 !important;}
.sv-cmp{display:grid;grid-template-columns:1fr 40px 1fr;gap:8px;align-items:stretch;}
.sv-cmp .arrow{display:grid;place-items:center;font-size:22px;color:#9AA39D;}
.sv-cmp .cmp{border:1px solid #E7EAE2;border-radius:16px;padding:16px;background:#F7F8F4;}
.sv-cmp .cmp.after{background:#FFFFFF;border:2px solid #0F1B15;}
.sv-cmp small{font-size:11px;letter-spacing:.12em;color:#6B766F;font-weight:700;}
.sv-cmp .st{display:flex;align-items:center;gap:8px;font-size:17px;font-weight:800;margin:8px 0 10px;color:#0F1B15;}
.sv-cmp .st i{width:10px;height:10px;border-radius:50%;}
.sv-cmp .st.g i{background:#4AD68C;}.sv-cmp .st.a i{background:#F2B544;}.sv-cmp .st.r i{background:#E8675B;}
.sv-cmp .kv{display:flex;justify-content:space-between;font-size:13px;color:#4A554F;padding:6px 0;border-top:1px solid #EEF0EA;}
.sv-cmp .kv b{color:#0F1B15;}
.sv-terms{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;}
.sv-terms .tm{border:1px solid #E7EAE2;border-radius:14px;padding:12px;text-align:center;background:#FFFFFF;}
.sv-terms .tm.on{border:2px solid #0F1B15;background:#F1F9DF;}
.sv-terms small{display:block;font-size:12px;color:#6B766F;font-weight:600;}
.sv-terms b{display:block;font-size:18px;font-weight:800;color:#0F1B15;margin:4px 0;}
.sv-terms em{display:block;font-style:normal;font-size:11.5px;color:#6B766F;}
.sv-rbi{font-size:13px;color:#4A554F;background:#F1F9DF;border-radius:14px;padding:12px 16px;margin-top:14px;}
.sv-rbi b{color:#0F1B15;}
:is(.st-key-sv_save_share) [data-testid="stDownloadButton"] button,:is(.st-key-sv_save_share) [data-testid="stLinkButton"] a{border-radius:999px !important;min-height:46px;}
.st-key-sv_save_share [data-testid="stDownloadButton"] button{background:#0F1B15 !important;border-color:#0F1B15 !important;}
.st-key-sv_save_share [data-testid="stDownloadButton"] button p{color:#FFFFFF !important;font-weight:700 !important;}
.st-key-sv_save_share [data-testid="stLinkButton"] a{background:#25D366 !important;border-color:#25D366 !important;}
.st-key-sv_save_share [data-testid="stLinkButton"] a p{color:#FFFFFF !important;font-weight:700 !important;}
@media (max-width:760px){.sv-cmp{grid-template-columns:1fr;}.sv-cmp .arrow{transform:rotate(90deg);}.sv-terms{grid-template-columns:repeat(2,1fr);}}
/* ---------- New result page ---------- */
.stMain:has(.st-key-res_answer) .block-container :is(.st-key-res_answer,.res-card,.st-key-res_banks,.st-key-res_improve,.st-key-res_next) :is(p,span,div,b,em,small,li,button,a):not([data-testid="stIconMaterial"]){font-family:'Plus Jakarta Sans','Mukta',sans-serif !important;}
.st-key-res_answer{background:#0F1B15 !important;border-radius:24px !important;padding:30px 34px 28px !important;position:relative;overflow:hidden;gap:0 !important;margin-top:6px;}
.st-key-res_answer::after{content:"";position:absolute;right:-90px;top:-120px;width:360px;height:360px;border-radius:50%;background:radial-gradient(circle,rgba(198,242,78,.22),transparent 65%);pointer-events:none;}
.ra-eyebrow{font-size:11.5px;letter-spacing:.14em;color:#9FB0A6;font-weight:700;}
.ra-head{font-size:34px;font-weight:800;letter-spacing:-1.1px;line-height:1.12;color:#FFFFFF;margin:10px 0 8px;}
.ra-head span{color:#C6F24E;}
.ra-sub{font-size:15px;color:#C9D3CC;}
.ra-meter{max-width:560px;margin-top:22px;position:relative;z-index:1;}
.ra-track{position:relative;display:flex;gap:4px;height:6px;}
.ra-track .z{flex:1;border-radius:99px;}
.ra-track .z.r{background:#E8675B;}.ra-track .z.a{background:#F2B544;}.ra-track .z.g{background:#4AD68C;}
.ra-track .mk{position:absolute;top:50%;width:16px;height:16px;border-radius:50%;background:#FFFFFF;transform:translate(-50%,-50%);border:3px solid #4AD68C;box-shadow:0 0 0 4px rgba(74,214,140,.25);}
.ra-track .mk.almost{border-color:#F2B544;box-shadow:0 0 0 4px rgba(242,181,68,.25);}
.ra-track .mk.work{border-color:#E8675B;box-shadow:0 0 0 4px rgba(232,103,91,.25);}
.ra-labels{display:grid;grid-template-columns:repeat(3,1fr);margin-top:9px;font-size:12px;color:#7F8F86;font-weight:600;}
.ra-labels span:nth-child(2){text-align:center;}.ra-labels span:nth-child(3){text-align:right;}
.ra-labels .on{font-weight:800;}.ra-labels .on.good{color:#7CE8A9;}.ra-labels .on.almost{color:#F7CC74;}.ra-labels .on.work{color:#F6958C;}
.ra-reasons{display:flex;flex-wrap:wrap;gap:8px 22px;margin:18px 0 0;font-size:13.5px;color:#DCE4DF;position:relative;z-index:1;}
.ra-reasons span{display:flex;align-items:center;gap:6px;}
.ra-reasons i{width:8px;height:8px;border-radius:50%;flex:none;margin-right:2px;}
.ra-reasons i.g{background:#4AD68C;}.ra-reasons i.a{background:#F2B544;}.ra-reasons i.r{background:#E8675B;}.ra-reasons i.n{background:#8FA197;}
.ra-reasons b{color:#FFFFFF;}.ra-reasons em{font-style:normal;color:#8FA197;}
.st-key-res_answer div[data-testid="stHorizontalBlock"]{position:relative;z-index:1;margin-top:20px;}
.stMain .block-container .st-key-res_answer button[data-testid="stBaseButton-primary"]{background:#C6F24E !important;border:none !important;border-radius:999px !important;min-height:46px;box-shadow:none !important;}
.stMain .block-container .st-key-res_answer button[data-testid="stBaseButton-primary"] p{color:#0F1B15 !important;font-weight:800 !important;font-size:14px !important;}
.stMain .block-container .st-key-res_answer button[data-testid="stBaseButton-primary"]:hover{background:#D4F86E !important;}
.stMain .block-container .st-key-res_answer button[data-testid="stBaseButton-secondary"]{background:transparent !important;border:1px solid rgba(255,255,255,.28) !important;border-radius:999px !important;min-height:46px;}
.stMain .block-container .st-key-res_answer button[data-testid="stBaseButton-secondary"] p{color:#FFFFFF !important;font-weight:700 !important;font-size:14px !important;}
.stMain .block-container .st-key-res_answer button[data-testid="stBaseButton-secondary"]:hover{border-color:rgba(255,255,255,.5) !important;background:rgba(255,255,255,.04) !important;}
.res-card,.st-key-res_banks,.st-key-res_improve,.st-key-res_next{background:#FFFFFF !important;border-radius:22px !important;box-shadow:0 1px 2px rgba(15,27,21,.06),0 12px 36px rgba(15,27,21,.08) !important;padding:26px 30px !important;}
.res-card{margin-top:4px;}
.st-key-res_banks,.st-key-res_improve,.st-key-res_next{gap:8px !important;}
.st-key-res_improve,.st-key-res_next{height:100%;}
.res-h{display:flex;align-items:center;font-size:19px;font-weight:800;letter-spacing:-.3px;color:#0F1B15;}
.res-num{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:50%;background:#0F1B15;color:#C6F24E;font-size:12px;font-weight:800;margin-right:10px;flex:none;}
.res-sub{font-size:13.5px;color:#6B766F;margin:4px 0 14px 34px;}
.res-nums{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;}
.res-nums .nb{background:#F7F8F4;border:1px solid #E7EAE2;border-radius:16px;padding:16px;}
.res-nums small{display:block;font-size:12.5px;color:#4A554F;font-weight:600;}
.res-nums b{display:block;font-size:26px;font-weight:800;letter-spacing:-.8px;margin:6px 0 2px;color:#0F1B15;}
.res-nums .nb.g b{color:#1F7A4D;}
.res-nums em{display:block;font-style:normal;font-size:12px;color:#6B766F;}
.res-nums em.warn{color:#B5523B;font-weight:600;}
.res-bar{display:flex;height:12px;border-radius:99px;overflow:hidden;margin:18px 0 8px;background:#E9ECE4;}
.res-leg{display:flex;justify-content:space-between;flex-wrap:wrap;gap:6px;font-size:12.5px;color:#4A554F;}
.res-leg i{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px;}
.res-banks{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;}
.res-banks .bk{border:1px solid #E7EAE2;border-radius:16px;padding:16px;}
.res-banks .top{display:flex;justify-content:space-between;align-items:center;gap:8px;}
.res-banks .top b{font-size:15px;color:#0F1B15;}
.res-banks .tag{font-size:11.5px;font-weight:700;border-radius:999px;padding:3px 9px;background:#E6F4EC;color:#1F7A4D;white-space:nowrap;}
.res-banks .r{font-size:22px;font-weight:800;letter-spacing:-.6px;margin-top:12px;color:#0F1B15;}
.res-banks .r small{font-size:12px;color:#6B766F;font-weight:600;letter-spacing:0;margin-left:4px;}
.res-banks p{font-size:12.3px;color:#6B766F;margin-top:6px !important;line-height:1.4;}
.res-close{display:flex;justify-content:space-between;gap:12px;align-items:center;border:1px dashed #E8C98A;background:#FFFBF1;border-radius:14px;padding:12px 16px;margin-top:10px;}
.res-close b{font-size:14px;color:#0F1B15;}.res-close p{font-size:12.8px;color:#6B766F;margin-top:2px !important;}
.res-close .ctag{font-size:11.5px;font-weight:700;border-radius:999px;padding:3px 9px;background:#FFF3DD;color:#9A6200;white-space:nowrap;}
.res-empty{font-size:14px;color:#4A554F;background:#F7F8F4;border-radius:14px;padding:14px 16px;}
.st-key-res_banks div[data-testid="stButton"] button{border-radius:999px !important;border:1px solid #E2E5DC !important;background:#FFFFFF !important;min-height:42px;margin-top:10px;}
.st-key-res_banks div[data-testid="stButton"] button p{font-weight:700 !important;color:#0F1B15 !important;font-size:13.5px !important;}
.res-list{list-style:none;margin:0 !important;padding:0 !important;}
.res-list li{display:flex;gap:10px;padding:10px 0;margin:0 !important;border-top:1px solid #EEF0EA;font-size:13.5px;}
.res-list li:first-child{border-top:none;}
.res-list li i{font-style:normal;width:22px;height:22px;border-radius:50%;flex:none;display:grid;place-items:center;font-size:11px;font-weight:800;background:#E6F4EC;color:#1F7A4D;}
.res-list li b{color:#0F1B15;}.res-list li p{font-size:12.3px;color:#6B766F;margin-top:2px !important;}
.res-step{display:flex;gap:10px;align-items:center;font-size:13.5px;margin-top:6px;}
.res-step i{font-style:normal;width:22px;height:22px;border-radius:50%;flex:none;display:grid;place-items:center;font-size:11px;font-weight:800;background:#0F1B15;color:#C6F24E;}
.res-step b{color:#0F1B15;}
.st-key-res_improve button[data-testid="stBaseButton-tertiary"],.st-key-res_next button[data-testid="stBaseButton-tertiary"],.st-key-res_next div[data-testid="stPageLink"] a{padding:0 0 0 32px !important;min-height:0 !important;background:transparent !important;border:none !important;box-shadow:none !important;}
.st-key-res_improve button[data-testid="stBaseButton-tertiary"]{padding-left:0 !important;margin-top:4px;}
.st-key-res_improve button[data-testid="stBaseButton-tertiary"] p,.st-key-res_next button[data-testid="stBaseButton-tertiary"] p,.st-key-res_next div[data-testid="stPageLink"] a p,.st-key-res_next div[data-testid="stPageLink"] a span{color:#1F7A4D !important;font-weight:700 !important;font-size:12.8px !important;}
.st-key-res_next div[data-testid="stPageLink"] a:hover{background:transparent !important;}
.st-key-res_next div[data-testid="stPageLink"]{margin:0 !important;}
.stMain .block-container .res-link{display:inline-block;padding-left:32px;color:#1F7A4D !important;font-weight:700;font-size:12.8px;text-decoration:none !important;}
.res-link:hover{text-decoration:underline !important;}
.st-key-res_answer,.st-key-res_banks,.st-key-res_improve,.st-key-res_next{box-sizing:border-box !important;}
.st-key-res_banks{margin-top:10px;}
:is(.st-key-res_answer,.st-key-res_banks,.st-key-res_improve,.st-key-res_next) [data-testid="stElementContainer"],:is(.st-key-res_answer,.st-key-res_banks,.st-key-res_improve,.st-key-res_next) [data-testid="stHorizontalBlock"],:is(.st-key-res_answer,.st-key-res_banks,.st-key-res_improve,.st-key-res_next) [data-testid="stElementContainer"] > div{width:100% !important;max-width:100% !important;}
.res-card{margin-bottom:0;}
.st-key-res_next{gap:2px !important;}
:is(.st-key-res_improve,.st-key-res_next) > div{flex-shrink:0 !important;}
:is(.st-key-res_answer,.st-key-res_banks,.st-key-res_improve,.st-key-res_next) [data-testid="stMarkdown"],:is(.st-key-res_answer,.st-key-res_banks,.st-key-res_improve,.st-key-res_next) [data-testid="stMarkdownContainer"]{margin-bottom:0 !important;}
.st-key-res_next .res-step{margin-top:0;padding:12px 0 6px;}
.res-list li p,.res-banks p,.res-close p{margin-bottom:0 !important;}
.res-list li div{line-height:1.4;}
.st-key-res_next div[data-testid="stPageLink"] a,.st-key-res_next button[data-testid="stBaseButton-tertiary"]{margin-top:0 !important;}
@media (max-width:760px){
 .st-key-res_answer{padding:22px 20px;}
 .ra-head{font-size:26px;}
 .res-nums,.res-banks{grid-template-columns:1fr;}
 .res-card,.st-key-res_banks,.st-key-res_improve,.st-key-res_next{padding:20px 18px;}
}
.wizard-side{position:relative;z-index:1;color:#FFFFFF;}
.ws-brand{font-weight:800;font-size:16px;letter-spacing:-.3px;color:#FFFFFF;}
.ws-brand span{color:#C6F24E;}
.ws-steps{list-style:none;margin:26px 0 0 !important;padding:0 !important;}
.ws-steps li{display:flex;align-items:center;gap:12px;padding:10px 0;margin:0 !important;font-size:14px;font-weight:600;color:#9FB0A6;}
.ws-steps li em{font-style:normal;}
.ws-steps li span{width:26px;height:26px;border-radius:50%;border:1.5px solid #3A4D42;display:grid;place-items:center;font-size:12px;flex:none;}
.ws-steps li.d{color:#DDE5DF;}
.ws-steps li.d span{background:#1F7A4D;border-color:#1F7A4D;color:#FFFFFF;}
.ws-steps li.c{color:#FFFFFF;font-weight:700;}
.ws-steps li.c span{background:#C6F24E;border-color:#C6F24E;color:#0F1B15;}
.ws-why{margin-top:30px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.10);border-radius:14px;padding:14px;font-size:12.5px;line-height:1.5;color:#C9D3CC;}
.ws-why b{display:block;color:#C6F24E;margin-bottom:6px;font-weight:800;letter-spacing:.2px;}
.ws-pill{display:inline-block;background:#F1F9DF;color:#0F1B15;border-radius:999px;padding:5px 11px;font-size:12px;font-weight:700;margin-bottom:6px;}
.wizard-card-title{font-weight:800 !important;letter-spacing:-1.1px !important;line-height:1.08 !important;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) button[data-testid="stBaseButton-primary"]{background:#0F1B15 !important;border-color:#0F1B15 !important;border-radius:999px !important;box-shadow:none !important;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) button[data-testid="stBaseButton-primary"] p{color:#FFFFFF !important;font-weight:700 !important;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) button[data-testid="stBaseButton-primary"]:hover{background:#1D3326 !important;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) button[data-testid="stBaseButton-secondary"]{border-radius:999px !important;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) button[data-testid="stBaseButton-pills"]{box-shadow:0 1px 2px rgba(15,27,21,.05) !important;}
@media (max-width:640px){
 div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:first-child{padding:18px 20px !important;}
 div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:first-child::after{display:none;}
 .ws-steps{display:flex;gap:6px;margin-top:12px !important;}
 .ws-steps li{padding:0;gap:0;}
 .ws-steps li em{display:none;}
 .ws-steps li.c{gap:8px;}.ws-steps li.c em{display:inline;font-size:13px;}
 .ws-why{margin-top:14px;}
 div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:last-child{padding:24px 20px !important;}
}
/* new font only inside the Check card and input boxes */
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) :is(p,span,div,label,li,em,b,strong,button,input,h1,h2,h3):not([data-testid="stIconMaterial"]):not([class*="material"]){font-family:'Plus Jakarta Sans','Mukta',sans-serif !important;}
[data-testid="stNumberInputField"],[data-testid="stTextInput"] input,[data-testid="stSelectbox"] [data-baseweb="select"] div,[data-baseweb="popover"] li[role="option"]{font-family:'Plus Jakarta Sans','Mukta',sans-serif !important;}
/* sidebar: steps + "Why we ask" follow you while scrolling, privacy note at the bottom */
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side){overflow:clip !important;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:first-child{display:flex !important;flex-direction:column !important;overflow:clip !important;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:first-child div[data-testid="stVerticalBlockBorderWrapper"],div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:first-child div[data-testid="stVerticalBlock"],div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:first-child div[data-testid="stElementContainer"],div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:first-child div[data-testid="stMarkdown"],div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:first-child div[data-testid="stMarkdownContainer"]{flex:1 1 auto !important;display:flex !important;flex-direction:column !important;overflow:visible !important;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:first-child .wizard-side{flex:1 1 auto;display:flex;flex-direction:column;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:first-child .ws-top{position:sticky;top:24px;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:first-child .ws-why{margin-top:28px !important;font-size:13px;padding:16px;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:first-child .ws-foot{margin-top:auto;padding-top:28px;font-size:12px;color:#7F9187;display:flex;align-items:center;gap:8px;}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:first-child .ws-foot i{width:7px;height:7px;border-radius:50%;background:#C6F24E;flex:none;}
@media (max-width:640px){ div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:first-child .ws-top{position:static;} div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:first-child .ws-why{margin-top:14px !important;} div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"] .wizard-side) > div[data-testid="stColumn"]:first-child .ws-foot{display:none;} }
.credit-sub{font-family:'Space Grotesk',sans-serif;font-size:15px;font-weight:700;color:#0F1B15;margin:4px 0 8px;}
.credit-help{font-size:12.5px;color:#4A554F;margin:-6px 0 14px;line-height:1.45;}
div[data-testid="stExpander"] summary, div[data-testid="stExpander"] summary:hover, div[data-testid="stExpander"] summary:focus{color:#0F1B15 !important;}
div[data-testid="stExpander"] summary p, div[data-testid="stExpander"] summary span{color:#0F1B15 !important;font-weight:600 !important;}
div[data-testid="stExpander"] summary svg{color:#0F1B15 !important;fill:#0F1B15 !important;}
div[data-testid="stExpander"] details{border:1px solid #E2E5DC !important;border-radius:14px !important;background:#FFFFFF;}
div[data-testid="stElementContainer"]:has(> iframe[data-testid="stIFrame"][height="0"]){position:absolute !important;width:0 !important;height:0 !important;overflow:hidden !important;margin:0 !important;}
</style>"""

def page_setup():
    try:
        st.set_page_config(page_title="Kreditly · Loan readiness",page_icon="🟩",layout="wide",initial_sidebar_state="collapsed")
    except Exception:
        pass
    st.markdown(CSS,unsafe_allow_html=True)

def safe_page_link(page: str, label: str | None = None, icon: str | None = None, disabled: bool = False, use_container_width: bool | None = None):
    """Safely render st.page_link with fallback for test runners."""
    try:
        return st.page_link(page, label=label, icon=icon, disabled=disabled, use_container_width=use_container_width)
    except Exception:
        if label:
            target_name = page.replace(".py", "").split("/")[-1].replace("1_", "").replace("2_", "").replace("3_", "").replace("4_", "").replace("5_", "").replace("6_", "")
            href = "/" if page == "app.py" else f"/{target_name}"
            st.markdown(f'<a href="{href}" target="_self" class="fallback-nav-link">{label}</a>', unsafe_allow_html=True)

def safe_switch_page(page: str):
    """Safely call st.switch_page."""
    try:
        st.switch_page(page)
    except Exception:
        pass

def _toggle_language():
    """Switch between English and Hindi before page text is rendered."""
    st.session_state.language = "हिं" if st.session_state.get("language", "EN") == "EN" else "EN"

def header(active=""):
    if "language" not in st.session_state:
        st.session_state.language = "EN"
    cur_lang = st.session_state.language

    active_map = {
        "home": "app",
        "check": "Check_Eligibility",
        "tools": "Tools",
        "guide": "Guide",
        "samples": "Sample_Cases",
    }
    cur_href = active_map.get(active, "")
    if cur_href:
        st.markdown(
            f'<style>'
            f'div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) a[data-testid="stPageLink-NavLink"][href="{cur_href}"] p,'
            f'div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) a[data-testid="stPageLink-NavLink"][href*="{cur_href}"] p'
            f'{{color:#0F1B15 !important;font-weight:700 !important;}}'
            f'div[data-testid="stHorizontalBlock"]:has(.hdr-lang-wrap) > div:nth-child(2) a[data-testid="stPageLink-NavLink"][href="{cur_href}"]'
            f'{{background:#E9ECE3 !important;}}'
            f'</style>',
            unsafe_allow_html=True,
        )

    col_logo, col_nav, col_lang = st.columns([2.2, 5.4, 2.4], vertical_alignment="center", gap="small")

    with col_logo:
        st.markdown('<div class="hdr-logo-wrap">', unsafe_allow_html=True)
        safe_page_link("app.py", label="kreditly")
        st.markdown('</div>', unsafe_allow_html=True)

    with col_nav:
        st.markdown('<div class="hdr-nav">', unsafe_allow_html=True)
        nav_items = [
            ("home", "app.py", t("nav_home")),
            ("check", "pages/1_Check_Eligibility.py", t("nav_check")),
            ("tools", "pages/4_Tools.py", t("nav_tools")),
            ("guide", "pages/5_Guide.py", t("nav_guide")),
            ("samples", "pages/2_Sample_Cases.py", t("nav_samples")),
        ]
        sub_cols = st.columns(5, gap="small", vertical_alignment="center")
        for (key, page, label), scol in zip(nav_items, sub_cols):
            with scol:
                cls = "hdr-link-active" if active == key else "hdr-link"
                st.markdown(f'<div class="hdr-nav-box {cls}">', unsafe_allow_html=True)
                safe_page_link(page, label=label)
                st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_lang:
        cls_lang = "lang-en" if cur_lang == "EN" else "lang-hi"
        st.markdown(f'<div class="hdr-lang-wrap {cls_lang}">', unsafe_allow_html=True)
        lang_col, cta_col = st.columns([1, 1.7], vertical_alignment="center", gap="small")
        with lang_col:
            btn_label = "**EN** · हिं" if cur_lang == "EN" else "EN · **हिं**"
            if st.button(btn_label, key="toggle_language", on_click=_toggle_language):
                st.rerun()
        with cta_col:
            if active != "check":
                st.markdown('<div class="hdr-cta-marker"></div>', unsafe_allow_html=True)
                safe_page_link("pages/1_Check_Eligibility.py", label=t("hdr_cta"))
        st.markdown('</div>', unsafe_allow_html=True)

def render_wizard_step_bar(current_step: int, total_steps: int = 5):
    """Render the 5 step names with checkmarks for completed, bold ink for current, muted for future, plus thin progress line."""
    step_keys = ["step_loan", "step_income", "step_emis", "step_credit", "step_about"]
    names = [t(k) for k in step_keys]
    
    items_html = []
    for idx, name in enumerate(names, start=1):
        if idx < current_step:
            cls = "step-done"
            label = f'<span style="color:#1F7A4D;font-weight:700;margin-right:3px;">✓</span> {name}'
        elif idx == current_step:
            cls = "step-current"
            label = f'<strong style="color:#0F1B15;font-weight:700;">{name}</strong>'
        else:
            cls = "step-future"
            label = f'<span style="color:#4A554F;font-weight:500;">{name}</span>'
        items_html.append(f'<span class="wizard-step-item {cls}">{label}</span>')

    pct = int(round((current_step / total_steps) * 100))
    steps_joined = " · ".join(items_html)

    st.markdown(
        f'<div class="wizard-step-header" style="margin-bottom:24px;">'
        f'<div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;font-size:13px;margin-bottom:10px;">'
        f'{steps_joined}'
        f'</div>'
        f'<div style="height:4px;background:#E9ECE4;border-radius:999px;overflow:hidden;width:100%;">'
        f'<div style="height:100%;width:{pct}%;background:#C6F24E;border-radius:999px;transition:width 0.3s ease;"></div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

def render_wizard_sidebar(current_step: int, total_steps: int = 5):
    """Dark left panel of the Check card: brand, the 5 steps, and a 'Why we ask' note."""
    step_keys = ["step_loan", "step_income", "step_emis", "step_credit", "step_about"]
    items = []
    for idx, key in enumerate(step_keys, start=1):
        if idx < current_step:
            cls, mark = "d", "✓"
        elif idx == current_step:
            cls, mark = "c", str(idx)
        else:
            cls, mark = "", str(idx)
        items.append(f'<li class="{cls}"><span>{mark}</span><em>{t(key)}</em></li>')
    st.markdown(
        f'<div class="wizard-side"><div class="ws-top">'
        f'<div class="ws-brand"><span>k</span>reditly · {t("ws_brand")}</div>'
        f'<ul class="ws-steps">{"".join(items)}</ul>'
        f'<div class="ws-why"><b>{t("ws_why_title")}</b>{t(f"ws_why_{current_step}")}</div>'
        f'</div><div class="ws-foot"><i></i>{t("ws_private")}</div></div>',
        unsafe_allow_html=True,
    )


def render_step_pill(current_step: int, total_steps: int = 5):
    st.markdown(f'<span class="ws-pill">{t("ws_step_pill", n=current_step, total=total_steps)}</span>', unsafe_allow_html=True)


def card(key: str | None = None):
    """Return a styled white container matching the design tokens."""
    return st.container(border=True)

def chip_selector(label: str, options: list[str], default_value: str, key: str) -> str:
    """Render modern tap-to-answer chips with fallback across Streamlit versions."""
    is_testing = "$$STREAMLIT_INTERNAL_KEY_TESTING" in st.session_state
    if not is_testing and hasattr(st, "pills"):
        val = st.pills(label, options, default=default_value, key=key)
        return val if val is not None else default_value
    elif not is_testing and hasattr(st, "segmented_control"):
        val = st.segmented_control(label, options, default=default_value, key=key)
        return val if val is not None else default_value
    else:
        idx = options.index(default_value) if default_value in options else 0
        return st.radio(label, options, index=idx, horizontal=True, key=key)

def render_running_emi(loan_amount: float, rate: float, tenure_months: int):
    """Render a compact running EMI estimate from screen 1 onward."""
    s = loan_summary(loan_amount, rate, tenure_months)
    st.markdown(
        f'<div style="background:#F1F9DF;border:1px solid #D5E8B1;border-radius:12px;padding:12px 16px;margin:8px 0 20px;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px;">'
        f'<span style="font-size:13px;color:#35443A;font-weight:600;">{t("running_emi_hint", amount=format_inr(s["emi"]))}</span>'
        f'<span style="font-size:12px;color:#52751E;">{tenure_months} {t("months")} @ {rate:.1f}%</span>'
        f'</div>',
        unsafe_allow_html=True,
    )
def footer():
    st.markdown('<div class="kd-footer-wrapper">', unsafe_allow_html=True)
    f_col1, f_col2 = st.columns([1, 1], vertical_alignment="center")
    with f_col1:
        st.markdown(f'<div class="footer-left">{t("footer_built_by")}</div>', unsafe_allow_html=True)
    with f_col2:
        st.markdown('<div class="footer-right">', unsafe_allow_html=True)
        sub1, sub2 = st.columns(2, gap="small", vertical_alignment="center")
        with sub1:
            safe_page_link("pages/3_Model_Insights.py", label=t("footer_how_models_work"))
        with sub2:
            safe_page_link("pages/6_About.py", label=t("footer_about_privacy"))
        st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

def render_feedback(key: str):
    """Render a lightweight 'Was this helpful?' feedback widget with no tracking."""
    st.markdown('<div style="margin-top:24px;padding-top:14px;border-top:1px solid var(--line);"></div>', unsafe_allow_html=True)
    feedback_key = f"fb_{key}"
    answered_key = f"fb_answered_{key}"

    if st.session_state.get(answered_key):
        st.markdown(
            f'<div style="font-size:13px;color:#1F7A4D;padding:6px 0;">'
            f'✅ {t("feedback_thanks")} <a href="https://github.com/revaank/kreditly/issues/new" target="_blank" rel="noopener noreferrer" style="color:#1F7A4D;text-decoration:underline;font-weight:600;">GitHub Issues ↗</a>'
            f'</div>',
            unsafe_allow_html=True,
        )
        return

    col_q, col_w = st.columns([1.15, 6], vertical_alignment="center")
    with col_q:
        st.markdown(f'<span style="font-size:14px;color:#4A554F;font-weight:600;">{t("feedback_helpful_q")}</span>', unsafe_allow_html=True)
    with col_w:
        is_testing = "$$STREAMLIT_INTERNAL_KEY_TESTING" in st.session_state
        if not is_testing and hasattr(st, "feedback"):
            val = st.feedback("thumbs", key=feedback_key)
            if val is not None:
                st.session_state[answered_key] = True
                st.rerun()
        else:
            b1, b2, _ = st.columns([1, 1, 8])
            with b1:
                if st.button("👍", key=f"btn_up_{key}"):
                    st.session_state[answered_key] = True
                    st.rerun()
            with b2:
                if st.button("👎", key=f"btn_down_{key}"):
                    st.session_state[answered_key] = True
                    st.rerun()
def page_intro(eyebrow: str, title: str, subtitle: str | None = None):
    """Render a common page intro block with green eyebrow, 40px Space Grotesk title, and 16px muted subtitle."""
    sub_html = f'<div class="page-intro-subtitle">{subtitle}</div>' if subtitle else ''
    st.markdown(
        f'<div class="page-intro-block">'
        f'<div class="page-intro-eyebrow">{eyebrow}</div>'
        f'<h1 class="page-intro-title">{title}</h1>'
        f'{sub_html}'
        f'</div>',
        unsafe_allow_html=True,
    )

def section_title(title,subtitle=None):
    st.markdown(f"## {title}")
    if subtitle: st.caption(subtitle)

def money_input(label,key,value,step=1000):
    """Text input that keeps rupee values readable with Indian digit grouping."""
    displayed=format_inr(value).replace("₹","")
    raw=st.text_input(f"{label} (₹)",value=displayed,key=f"money_{key}")
    cleaned=raw.replace("₹","").replace(",","").replace(" ","")
    try:
        amount=float(cleaned) if cleaned else 0.0
        if amount < 0: raise ValueError
        return int(amount),True
    except ValueError:
        st.caption(t("money_input_hint"))
        return int(value),False

def contribution_chart(contributions,height=330):
    """Render the same color-coded explanation chart on results and examples."""
    labels=[t("feature_"+item["feature"]) for item in contributions]
    colors=["#F87171" if item["contribution"]>0 else "#34D399" for item in contributions]
    figure=go.Figure(go.Bar(x=[item["contribution"] for item in contributions],y=labels,orientation="h",marker_color=colors))
    figure.update_layout(height=height,margin=dict(l=10,r=10,t=12,b=20),paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",xaxis_title=t("contribution_axis"),yaxis=dict(autorange="reversed"))
    st.plotly_chart(figure,use_container_width=True)

def format_risk_pct(risk: float) -> str:
    """Format risk probability into a percentage string, never displaying 0%."""
    try:
        val = float(risk)
    except (TypeError, ValueError):
        val = 0.0
    if val < 0.01:
        return t("risk_under_one")
    return f"{round(val * 100)}%"

def result_card(result, show_risk_details=True):
    band=result.get("readiness_band","fair")
    tone={"good":"strong","fair":"borderline","needs_work":"risky"}.get(band,"borderline")
    risk_val = float(result.get("risk", 0.0))
    risk_display = format_risk_pct(risk_val)
    meter_pct = max(6, min(100, round(risk_val * 100))) if risk_val > 0 else 6
    title=t(f"readiness_{band}")
    st.markdown(f'<div class="result-card {tone}"><div class="small-label">{t("readiness_band")}</div><div class="risk-number" style="font-size:34px">{title}</div><div class="muted">{t("dummy_notice")}</div><div style="height:14px"></div><div class="risk-track"><div class="risk-fill {tone}" style="width:{meter_pct}%"></div></div></div>',unsafe_allow_html=True)
    if show_risk_details:
        with st.expander(t("risk_details")):
            st.metric(t("calibrated_risk"), risk_display)
    else:
        st.caption(f'{t("risk_details")}: {t("calibrated_risk")} {risk_display}')

def format_whatif_delta(delta: float) -> str:
    """Format the change in risk points into localized text."""
    pts = round(abs(delta) * 100)
    if pts == 0:
        return t("no_change")
    if delta < 0:
        label = t("point_lower", points=pts) if pts == 1 else t("points_lower", points=pts)
        return f"↓ {label}"
    label = t("point_higher", points=pts) if pts == 1 else t("points_higher", points=pts)
    return f"↑ {label}"

def render_whatif_result(result, original, show_risk_details=True):
    """Show a calibrated readiness band and a neutral/colored risk delta."""
    band = t(f"readiness_{result.get('readiness_band', 'fair')}")
    delta = float(result["risk"]) - float(original["risk"])
    pts = round(abs(delta) * 100)
    if pts == 0:
        delta_html = f'<span class="delta-neutral">{t("no_change")}</span>'
    elif delta < 0:
        label = t("point_lower", points=pts) if pts == 1 else t("points_lower", points=pts)
        delta_html = f'<span class="delta-down">↓ {label}</span>'
    else:
        label = t("point_higher", points=pts) if pts == 1 else t("points_higher", points=pts)
        delta_html = f'<span class="delta-up">↑ {label}</span>'
    st.markdown(
        f'<div class="whatif-result"><div class="small-label">{t("simulator_result")}</div>'
        f'<strong>{band}</strong><div>{delta_html}</div></div>', unsafe_allow_html=True,
    )
    detail = f'{t("calibrated_risk")}: {format_risk_pct(result["risk"])} · {t("original_risk")}: {format_risk_pct(original["risk"])}'
    if show_risk_details:
        with st.expander(t("risk_details")):
            st.caption(detail)
    else:
        st.caption(f'{t("risk_details")}: {detail}')

def render_emi_planner(principal: float, rate: float, selected_months: int):
    """Render a 12/24/36/48/60 month EMI and total interest comparison grid."""
    section_title(t("v2_feature4"), t("v2_feature4_body"))
    terms = [12, 24, 36, 48, 60]
    cols = st.columns(len(terms))
    for term, col in zip(terms, cols):
        s = loan_summary(principal, rate, term)
        is_selected = (int(term) == int(selected_months))
        highlight_style = 'border: 2px solid #0F1B15; background: #F1F9DF;' if is_selected else 'border: 1px solid #E2E5DC; background: #FFFFFF;'
        badge = f'<span style="background:#0F1B15;color:#C6F24E;border-radius:999px;padding:3px 8px;font-size:11px;font-weight:700;">{t("selected_term")}</span>' if is_selected else ''
        with col:
            col.markdown(
                f'<div style="{highlight_style} border-radius: 14px; padding: 14px; text-align: center; height: 100%;">'
                f'<div style="min-height: 22px; margin-bottom: 4px;">{badge}</div>'
                f'<div style="font-size: 15px; font-weight: 700; color: #0F1B15; margin-bottom: 8px;">{term} {t("months")}</div>'
                f'<div style="font-size: 18px; font-weight: 700; color: #0F1B15; font-family: Sora, sans-serif;">{format_inr(s["emi"])}</div>'
                f'<div style="font-size: 11px; color: #4A554F; margin-bottom: 10px;">{t("per_month")}</div>'
                f'<div style="border-top: 1px solid #E2E5DC; padding-top: 8px; font-size: 11px; color: #4A554F;">{t("total_interest")}:<br><b>{format_inr(s["interest"])}</b></div>'
                f'</div>',
                unsafe_allow_html=True,
            )

def build_download_report(result: dict, summary: dict, ratio: float, bank_results=None) -> str:
    """Build the plain text report containing readiness band, lender results, and disclaimer."""
    from .bank_checker import count_meets, load_bank_rules
    band_name = t(f"readiness_{result.get('readiness_band', 'fair')}")
    label_key = {"STRONG": "strong", "BORDERLINE": "borderline", "RISKY": "risky"}.get(
        result.get("label", "BORDERLINE"), "borderline"
    )
    report_lines = [
        t("report"),
        t("report_dummy"),
        t("readiness_result", band=band_name),
        f'{t("risk_details")}: {t("calibrated_risk")} {format_risk_pct(result.get("risk", 0.0))} ({t(label_key)})',
        f'{t("monthly_emi")}: {format_inr(summary.get("emi", 0.0))}',
        f'{t("salary_emi")}: {ratio:.1f}%',
    ]
    if bank_results is not None:
        report_lines.append(t("bank_summary", count=count_meets(bank_results), total=len(bank_results)))
        for item in bank_results:
            st_key = "qualify_badge_limited" if item["status"] == "limited" else f"bank_status_{item['status']}"
            report_lines.append(f'{item["name"]}: {t(st_key)}')
    try:
        bank_metadata = load_bank_rules()
        report_lines.extend([
            t("bank_last_checked", date=bank_metadata.get("last_checked", "")),
            t("bank_disclaimer"),
        ])
    except Exception:
        report_lines.append(t("bank_disclaimer"))
    report_lines.append(t("report_no_personal"))
    return "\n".join(report_lines)

def chip_number(label, chip_map, value, chip_key, num_key, min_value, max_value, step=1):
    """Preset chips + 'Custom' number box kept in sync via callbacks (no crash)."""
    rev = {int(v): k for k, v in chip_map.items()}
    options = list(chip_map.keys()) + ["Custom"]
    value = int(min(max(int(value), min_value), max_value))

    def _on_chip():
        lab = st.session_state.get(chip_key)
        if lab in chip_map:
            st.session_state[num_key] = int(chip_map[lab])
        elif lab is None:
            st.session_state[chip_key] = rev.get(int(st.session_state.get(num_key, value)), "Custom")

    def _on_num():
        st.session_state[chip_key] = rev.get(int(st.session_state[num_key]), "Custom")

    if num_key not in st.session_state:
        st.session_state[num_key] = value
    if chip_key not in st.session_state:
        st.session_state[chip_key] = rev.get(int(st.session_state[num_key]), "Custom")

    is_testing = "$$STREAMLIT_INTERNAL_KEY_TESTING" in st.session_state
    if not is_testing and hasattr(st, "pills"):
        st.pills(label, options, key=chip_key, on_change=_on_chip)
    else:
        st.radio(label, options, key=chip_key, horizontal=True, on_change=_on_chip)
    st.number_input(label, min_value=min_value, max_value=max_value, step=step,
                    key=num_key, on_change=_on_num, label_visibility="collapsed")
    return int(st.session_state[num_key])
