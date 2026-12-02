"""New look for the Banks, Fixes, Plan and Save sections of the result page."""
from __future__ import annotations

import streamlit as st

from src.bank_checker import check_all, count_meets, load_bank_rules
from src.bank_ui import STATUS_ICON, _translate_note, _value_text, get_lender_key_reason
from src.finance import format_inr, loan_summary
from src.readiness import standing
from src.translations import t

STATUS_ORDER = {"meets": 0, "close": 1, "not_yet": 2, "limited": 3}
LEVEL = {"good": "g", "almost": "a", "work": "r"}


def _lang_hi() -> bool:
    return st.session_state.get("language") == "हिं"


def _rate_text(lender: dict) -> str:
    r_from, r_to = lender.get("interest_rate_from"), lender.get("interest_rate_to")
    if r_from is None:
        return t("bank_interest_not_published")
    return f"{r_from:.1f}%–{r_to:.1f}%" if r_to is not None else f"{t('res_from')} {r_from:.1f}%"


def _lender_rules(lender: dict, last_checked: str):
    if lender.get("requires_salary_account"):
        note = lender.get("salary_account_note_hi") if _lang_hi() and lender.get("salary_account_note_hi") else lender.get("salary_account_note")
        if note:
            st.markdown(f'<div class="sv-note">{note}</div>', unsafe_allow_html=True)
    fee = lender.get("processing_fee")
    if isinstance(fee, dict):
        fee_text = fee.get("text_hi") if _lang_hi() and fee.get("text_hi") else fee.get("text")
        if fee_text:
            st.markdown(f'<div class="sv-fee"><b>{t("bank_processing_fee")}:</b> {fee_text}</div>', unsafe_allow_html=True)
    rows = ""
    for row in lender["rules"]:
        extra = ""
        if row.get("message_key"):
            extra += f'<div class="sv-rule-note">{t(row["message_key"], **row.get("message_values", {}))}</div>'
        note = _translate_note(lender["id"], row["key"], row.get("note"), row.get("note_hi"))
        if note:
            extra += f'<div class="sv-rule-note">{t("bank_note_label")}: {note}</div>'
        rel = t("bank_official") if row.get("reliability") == "official" else t("bank_typical")
        rows += (
            f'<div class="sv-rule"><span class="ic">{STATUS_ICON[row["status"]]}</span>'
            f'<div><b>{t("bank_rule_" + row["key"])}</b><p>{_value_text(row, lender)}</p>{extra}</div>'
            f'<span class="rel">{rel}</span></div>'
        )
    st.markdown(f'<div class="sv-rules">{rows}</div>', unsafe_allow_html=True)
    links = ""
    if lender.get("official_page"):
        links += f'<a href="{lender["official_page"]}" target="_blank" rel="noopener noreferrer">{t("visit_official_page")} ↗</a>'
    if last_checked:
        links += f'<span>{t("bank_checked_date", date=last_checked)}</span>'
    if links:
        st.markdown(f'<div class="sv-links">{links}</div>', unsafe_allow_html=True)


def render_banks_section(bank_results: list[dict]):
    meta = load_bank_rules()
    last_checked = meta.get("last_checked", "")
    counts = {s: sum(1 for x in bank_results if x.get("status") == s) for s in STATUS_ORDER}
    st.markdown(
        f'<div class="sv-counts">'
        f'<span><i class="g"></i><b>{counts["meets"]}</b> {t("res_fit")}</span>'
        f'<span><i class="a"></i><b>{counts["close"]}</b> {t("res_close_l")}</span>'
        f'<span><i class="r"></i><b>{counts["not_yet"]}</b> {t("res_notyet_l")}</span>'
        f'<span><i class="n"></i><b>{counts["limited"]}</b> {t("res_limited_l")}</span>'
        f'</div>',
        unsafe_allow_html=True,
    )
    options = ["all", "meets", "close", "not_yet"]
    labels = {"all": t("res_f_all"), "meets": t("res_fit"), "close": t("res_close_l"), "not_yet": t("res_notyet_l")}
    with st.container(key="sv_filter"):
        choice = st.segmented_control(
            t("res_filter"), options, format_func=lambda o: labels[o], key="bank_filter",
            default="all", label_visibility="collapsed",
        ) or "all"
    shown = [x for x in bank_results if choice == "all" or x.get("status") == choice]
    shown.sort(key=lambda x: (STATUS_ORDER.get(x.get("status"), 4), x.get("interest_rate_from") or 99))
    with st.container(key="sv_banks"):
        if not shown:
            st.markdown(f'<div class="res-empty">{t("res_none_here")}</div>', unsafe_allow_html=True)
        last_group = None
        for lender in shown:
            status = lender.get("status")
            if status != last_group:
                last_group = status
                n = counts.get(status, 0)
                dot = {"meets": "g", "close": "a", "not_yet": "r"}.get(status, "n")
                st.markdown(f'<div class="sv-group"><i class="{dot}"></i>{t(f"res_grp_{status}").upper()} · {n}</div>', unsafe_allow_html=True)
            label = f"**{lender['name']}**  ·  {t(f'res_st_{status}')}  ·  {_rate_text(lender)}"
            with st.container(key=f"lend_{status}_{lender['id']}"):
                with st.expander(label):
                    if status != "meets":
                        st.markdown(f'<div class="sv-why">{get_lender_key_reason(lender)}</div>', unsafe_allow_html=True)
                    _lender_rules(lender, last_checked)
    disclaimer = meta.get("disclaimer_hi") if _lang_hi() and meta.get("disclaimer_hi") else meta.get("disclaimer", t("bank_disclaimer"))
    st.markdown(f'<div class="sv-disclaimer">{disclaimer}</div>', unsafe_allow_html=True)


def render_fixes_section(action_items: list[dict], on_plan):
    if not action_items:
        st.markdown(f'<div class="sv-allgood"><b>✓</b>{t("no_fixes_needed")}</div>', unsafe_allow_html=True)
        return
    top, rest = action_items[0], action_items[1:]
    with st.container(key="sv_topfix"):
        st.markdown(
            f'<div class="ra-eyebrow">{t("res_topfix")}</div>'
            f'<div class="sv-top-text">{top["text"]}</div>'
            f'<div class="sv-top-note">{top["note"]}</div>',
            unsafe_allow_html=True,
        )
        c1, _ = st.columns([1.3, 3])
        with c1:
            if st.button(t("res_try_plan"), key="sv_btn_try_plan", type="primary", use_container_width=True):
                on_plan()
    model_items = [x for x in rest if x.get("is_top")]
    lender_items = [x for x in rest if not x.get("is_top")]
    for title, items, start in ((t("res_more_fixes"), model_items, 2), (t("res_lender_fixes"), lender_items, None)):
        if not items:
            continue
        li = "".join(
            f'<li><i>{(start + n) if start else "•"}</i><div><b>{x["text"]}</b><p>{x["note"]}</p></div></li>'
            for n, x in enumerate(items)
        )
        st.markdown(f'<div class="res-card sv-card"><div class="sv-card-h">{title}</div><ul class="res-list">{li}</ul></div>', unsafe_allow_html=True)


def render_term_strip(principal: float, rate: float, selected: int):
    cells = ""
    for term in (12, 24, 36, 48, 60):
        s = loan_summary(principal, rate, term)
        on = " on" if int(term) == int(selected) else ""
        cells += (
            f'<div class="tm{on}"><small>{term} {t("months")}</small><b>{format_inr(s["emi"])}</b>'
            f'<em>{t("res_interest_short")} {format_inr(s["interest"])}</em></div>'
        )
    st.markdown(
        f'<div class="res-card sv-card"><div class="sv-card-h">{t("res_terms_title")}</div>'
        f'<div class="sv-card-sub">{t("res_terms_sub", amt=format_inr(principal))}</div><div class="sv-terms">{cells}</div></div>',
        unsafe_allow_html=True,
    )


def render_plan_compare(before: dict, new_values: dict, monthly_salary, emi_old, new_emi, cibil_val, risk_line: str):
    try:
        new_results = check_all(new_values, load_bank_rules())
    except Exception:
        new_results = []
    after_met, after_total = count_meets(new_results), len(new_results)
    after_foir = round((emi_old + new_emi) / monthly_salary * 100, 1) if monthly_salary > 0 else 100.0
    after_status = standing(after_foir, cibil_val, after_met, after_total)

    def col(title, d, cls=""):
        lvl = LEVEL[d["status"]]
        return (
            f'<div class="cmp {cls}"><small>{title}</small>'
            f'<div class="st {lvl}"><i></i>{t("res_m_" + d["status"])}</div>'
            f'<div class="kv"><span>{t("res_n_emi")}</span><b>{format_inr(d["emi"])}</b></div>'
            f'<div class="kv"><span>{t("res_salary_on_emi")}</span><b>{d["foir"]:.0f}%</b></div>'
            f'<div class="kv"><span>{t("res_lenders_fit")}</span><b>{d["met"]} / {d["total"]}</b></div></div>'
        )

    after = {"status": after_status, "emi": new_emi, "foir": after_foir, "met": after_met, "total": after_total}
    st.markdown(
        f'<div class="res-card sv-card"><div class="sv-card-h">{t("res_cmp_title")}</div>'
        f'<div class="sv-cmp">{col(t("res_cmp_now"), before)}<div class="arrow">→</div>{col(t("res_cmp_after"), after, "after")}</div>'
        + (f'<div class="sv-card-sub" style="margin:12px 0 0">{risk_line}</div>' if risk_line else "")
        + "</div>",
        unsafe_allow_html=True,
    )
