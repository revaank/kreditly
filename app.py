"""Kreditly home page: loan readiness preparation for first-time borrowers in India."""
from __future__ import annotations

from datetime import datetime
from pathlib import Path
import streamlit as st

from src.bank_checker import load_bank_rules
from src.translations import t
from src.ui import footer, header, page_setup, safe_page_link, safe_switch_page

page_setup()
header("home")

assets_dir = Path(__file__).resolve().parent / "assets"
css_content = (assets_dir / "home.css").read_text(encoding="utf-8")
st.markdown(f"<style>{css_content}</style>", unsafe_allow_html=True)

# Build dynamic lenders list & last_checked date
try:
    bank_data = load_bank_rules()
    lenders_list = bank_data.get("lenders", [])
    raw_date = bank_data.get("last_checked", "2026-11-27")
    try:
        dt = datetime.strptime(raw_date, "%Y-%m-%d")
        formatted_date = dt.strftime("%d %b %Y")
    except Exception:
        formatted_date = raw_date
except Exception:
    lenders_list = []
    formatted_date = "27 Nov 2026"

if lenders_list:
    lender_grid_items = "".join([
        f'<span style="background: #F5F6F1; border-radius: 10px; padding: 12px">{l.get("short_name", l.get("name"))}</span>'
        for l in lenders_list
    ])
else:
    default_lenders = [
        "SBI", "HDFC Bank", "ICICI Bank", "Axis Bank", "Kotak",
        "PNB", "Bank of Baroda", "Canara Bank", "Union Bank", "IndusInd",
        "IDFC FIRST", "Federal Bank", "Bajaj Finance", "Tata Capital", "Aditya Birla"
    ]
    lender_grid_items = "".join([
        f'<span style="background: #F5F6F1; border-radius: 10px; padding: 12px">{name}</span>'
        for name in default_lenders
    ])

# Hero section
st.markdown('<div class="home-hero-container">', unsafe_allow_html=True)
col_left, col_right = st.columns([1.1, 0.9], gap="large", vertical_alignment="center")

with col_left:
    st.markdown('<div class="home-hero-left">', unsafe_allow_html=True)
    st.markdown(
        f'<div style="display: flex; flex-direction: column; gap: 24px">'
        f'<span style="font-size: 13px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: #1F7A4D">{t("home_hero_eyebrow")}</span>'
        f'<h1 class="sg" style="margin: 0; font-size: 60px; line-height: 1.03; letter-spacing: -0.03em">{t("home_hero_title")}</h1>'
        f'<p style="margin: 0; font-size: 19px; line-height: 1.55; max-width: 520px" class="muted">{t("home_hero_subtext")}</p>'
        f'</div>',
        unsafe_allow_html=True,
    )

    cta_c1, cta_c2 = st.columns([1.2, 1.0], vertical_alignment="center", gap="medium")
    with cta_c1:
        st.markdown('<div class="hero-cta-btn">', unsafe_allow_html=True)
        safe_page_link("pages/1_Check_Eligibility.py", label=f'{t("home_hero_cta")} →')
        st.markdown('</div>', unsafe_allow_html=True)
    with cta_c2:
        st.markdown('<div class="hero-example-btn">', unsafe_allow_html=True)
        safe_page_link("pages/2_Sample_Cases.py", label=t("home_hero_example"))
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown(
        f'<div style="display: flex; flex-wrap: wrap; gap: 18px; font-size: 14px; margin-top: 4px" class="muted">'
        f'<span>{t("home_hero_trust1")}</span>'
        f'<span>{t("home_hero_trust2")}</span>'
        f'<span>{t("home_hero_trust3")}</span>'
        f'</div>',
        unsafe_allow_html=True,
    )

    st.markdown('<div class="hero-tools-line">', unsafe_allow_html=True)
    t_cols = st.columns([1.7, 1.4, 1.4, 1.4, 1.4], vertical_alignment="center", gap="small")
    with t_cols[0]:
        st.markdown(f'<span class="muted" style="font-size: 15px; white-space: nowrap;">{t("home_tools_label")}</span>', unsafe_allow_html=True)
    with t_cols[1]:
        st.markdown('<div class="hero-tool-btn">', unsafe_allow_html=True)
        if st.button(t("home_tools_compare"), key="btn_tools_compare"):
            st.session_state["tools_tab"] = "compare"
            safe_switch_page("pages/4_Tools.py")
        st.markdown('</div>', unsafe_allow_html=True)
    with t_cols[2]:
        st.markdown('<div class="hero-tool-btn">', unsafe_allow_html=True)
        if st.button(t("home_tools_safety"), key="btn_tools_safety"):
            st.session_state["tools_tab"] = "safety"
            safe_switch_page("pages/4_Tools.py")
        st.markdown('</div>', unsafe_allow_html=True)
    with t_cols[3]:
        st.markdown('<div class="hero-tool-btn">', unsafe_allow_html=True)
        if st.button(t("home_tools_rejected"), key="btn_tools_rejected"):
            st.session_state["tools_tab"] = "rejected"
            safe_switch_page("pages/4_Tools.py")
        st.markdown('</div>', unsafe_allow_html=True)
    with t_cols[4]:
        st.markdown('<div class="hero-tool-btn">', unsafe_allow_html=True)
        if st.button(t("home_tools_guide"), key="btn_tools_guide"):
            safe_switch_page("pages/5_Guide.py")
        st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col_right:
    st.markdown(
        f'<div class="card" style="padding: 28px; display: flex; flex-direction: column; gap: 20px; box-shadow: 0 24px 60px -30px rgba(15,27,21,0.35)">'
        f'<div style="display: flex; justify-content: space-between; align-items: center">'
        f'<span style="font-size: 12px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase" class="muted">{t("home_card_result")}</span>'
        f'<span style="font-size: 12px; font-weight: 600; background: #E7F4DD; color: #1F7A4D; padding: 5px 10px; border-radius: 999px">{t("home_card_example")}</span>'
        f'</div>'
        f'<div style="display: flex; align-items: center; gap: 14px">'
        f'<span style="width: 44px; height: 44px; border-radius: 50%; background: #1F7A4D; color: #FFFFFF; display: grid; place-items: center; font-size: 22px">✓</span>'
        f'<h2 class="sg" style="margin: 0; font-size: 26px; line-height: 1.15">{t("home_card_title")}</h2>'
        f'</div>'
        f'<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px">'
        f'<div style="background: #F5F6F1; border-radius: 14px; padding: 16px"><div style="font-size: 13px" class="muted">{t("home_card_safely_borrow")}</div><div class="sg" style="font-size: 26px; font-weight: 700; color: #1F7A4D">{t("home_card_safely_borrow_val")}</div></div>'
        f'<div style="background: #F5F6F1; border-radius: 14px; padding: 16px"><div style="font-size: 13px" class="muted">{t("home_card_lenders_matched")}</div><div class="sg" style="font-size: 26px; font-weight: 700">{t("home_card_lenders_matched_val")}</div></div>'
        f'</div>'
        f'<div>'
        f'<div style="display: flex; justify-content: space-between; font-size: 13px; margin-bottom: 8px"><span class="muted">{t("home_card_salary_emi")}</span><strong>{t("home_card_salary_emi_val")}</strong></div>'
        f'<div style="height: 10px; border-radius: 99px; background: #E9ECE4; overflow: hidden"><div style="width: 23%; height: 100%; background: #1F7A4D"></div></div>'
        f'<div style="font-size: 12px; margin-top: 6px" class="muted">{t("home_card_foir_caption")}</div>'
        f'</div>'
        f'<div style="display: flex; gap: 8px; flex-wrap: wrap; font-size: 13px; font-weight: 600">'
        f'<span style="background: #E7F4DD; color: #1F7A4D; padding: 6px 10px; border-radius: 8px">● SBI</span>'
        f'<span style="background: #E7F4DD; color: #1F7A4D; padding: 6px 10px; border-radius: 8px">● HDFC</span>'
        f'<span style="background: #E7F4DD; color: #1F7A4D; padding: 6px 10px; border-radius: 8px">● ICICI</span>'
        f'<span style="background: #FDF1DC; color: #8A5A00; padding: 6px 10px; border-radius: 8px">● IndusInd</span>'
        f'<span style="padding: 6px 4px" class="muted">{t("home_card_more_lenders")}</span>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

st.markdown('</div>', unsafe_allow_html=True)

# Lower sections: How it works + Lenders
st.markdown(
    f'<div class="home-sections-wrap" style="color: #0F1B15; font-family: Inter, \'Mukta\', system-ui, sans-serif">'
    f'<main style="max-width: 1200px; margin: 0 auto; padding: 64px 32px 0; display: flex; flex-direction: column; gap: 88px">'
    f'<section class="band" style="display: flex; flex-direction: column; gap: 32px">'
    f'<h2 class="sg" style="margin: 0; font-size: 30px; letter-spacing: -0.01em">{t("home_how_title")}</h2>'
    f'<div style="position: relative; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 40px">'
    f'<div style="position: absolute; top: 26px; left: 52px; right: 33%; height: 2px; background: #D7DCCF"></div>'
    f'<div style="position: absolute; top: 26px; left: 40%; right: 12%; height: 2px; background: #D7DCCF"></div>'
    f'<div style="position: relative; display: flex; flex-direction: column; gap: 14px">'
    f'<span class="sg" style="width: 52px; height: 52px; border-radius: 50%; background: #C6F24E; display: grid; place-items: center; font-size: 22px; font-weight: 700">1</span>'
    f'<strong class="sg" style="font-size: 21px">{t("home_step1_title")}</strong>'
    f'<span style="font-size: 15px; line-height: 1.55" class="muted">{t("home_step1_desc")}</span>'
    f'</div>'
    f'<div style="position: relative; display: flex; flex-direction: column; gap: 14px">'
    f'<span class="sg" style="width: 52px; height: 52px; border-radius: 50%; background: #C6F24E; display: grid; place-items: center; font-size: 22px; font-weight: 700">2</span>'
    f'<strong class="sg" style="font-size: 21px">{t("home_step2_title")}</strong>'
    f'<span style="font-size: 15px; line-height: 1.55" class="muted">{t("home_step2_desc")}</span>'
    f'</div>'
    f'<div style="position: relative; display: flex; flex-direction: column; gap: 14px">'
    f'<span class="sg" style="width: 52px; height: 52px; border-radius: 50%; background: #C6F24E; display: grid; place-items: center; font-size: 22px; font-weight: 700">3</span>'
    f'<strong class="sg" style="font-size: 21px">{t("home_step3_title")}</strong>'
    f'<span style="font-size: 15px; line-height: 1.55" class="muted">{t("home_step3_desc")}</span>'
    f'</div>'
    f'</div>'
    f'</section>'
    f'<section class="card" style="padding: 28px 32px; display: flex; flex-direction: column; gap: 18px">'
    f'<div style="display: flex; justify-content: space-between; align-items: baseline">'
    f'<strong class="sg" style="font-size: 19px">{t("home_lenders_title")}</strong>'
    f'<span style="font-size: 13px" class="muted">{t("home_lenders_updated", date=formatted_date)}</span>'
    f'</div>'
    f'<div style="display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 10px; font-size: 14px; font-weight: 600; text-align: center">'
    f'{lender_grid_items}'
    f'</div>'
    f'</section>'
    f'</main>'
    f'</div>',
    unsafe_allow_html=True,
)

footer()
