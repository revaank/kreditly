"""New result page: answer first, then the loan in 3 numbers, banks, fixes and next steps."""
from __future__ import annotations

import streamlit as st

from src.bank_ui import _value_text
from src.finance import format_inr
from src.readiness import normalize_cibil
from src.translations import t

GREEN, AMBER, RED, GREY = "g", "a", "r", "n"
MARKER_POS = {"work": 16, "almost": 50, "good": 84}


def _foir_level(pct: float) -> str:
    if pct <= 40:
        return GREEN
    if pct <= 55:
        return AMBER
    return RED


def _cibil_level(norm: str) -> str:
    return {"excellent": GREEN, "good": GREEN, "average": AMBER, "low": RED, "no_history": AMBER}.get(norm, GREY)


def _lender_level(met: int, total: int) -> str:
    if total and met >= total / 2:
        return GREEN
    if met >= 1:
        return AMBER
    return RED


def _first_gap(lender: dict) -> str:
    """Plain text of the first rule a 'close' lender does not fully meet."""
    for row in lender.get("rules", []):
        if row.get("status") in ("fail", "warn"):
            return f"{t('bank_rule_' + row['key'])}: {_value_text(row, lender)}"
    return t("bank_status_close")


def render_answer_card(status, loan_asked, foir_pct, cibil_val, met, total, close_count, on_banks, on_edit):
    cibil_norm = normalize_cibil(cibil_val)
    f_lvl, c_lvl, l_lvl = _foir_level(foir_pct), _cibil_level(cibil_norm), _lender_level(met, total)
    f_tail = {GREEN: "res_r_foir_g", AMBER: "res_r_foir_a", RED: "res_r_foir_r"}[f_lvl]
    lend_tail = t("res_r_lenders_close", c=close_count) if close_count else ""
    reasons = (
        f'<span><i class="{f_lvl}"></i>{t("res_r_foir", p=f"{foir_pct:.0f}")} <em>· {t(f_tail)}</em></span>'
        f'<span><i class="{c_lvl}"></i>{t("res_r_cibil", band=t("res_cibil_" + cibil_norm))}</span>'
        f'<span><i class="{l_lvl}"></i>{t("res_r_lenders", m=met, n=total)}'
        + (f' <em>· {lend_tail}</em>' if lend_tail else "")
        + "</span>"
    )
    labels = "".join(
        f'<span class="{"on " + s if s == status else ""}">{t("res_m_" + s)}</span>' for s in ("work", "almost", "good")
    )
    with st.container(key="res_answer"):
        st.markdown(
            f'<div class="ra-eyebrow">{t("res_eyebrow")}</div>'
            f'<div class="ra-head">{t("res_head_" + status, amt=f"<span>{format_inr(loan_asked)}</span>")}</div>'
            f'<div class="ra-sub">{t("res_sub_" + status)}</div>'
            f'<div class="ra-meter"><div class="ra-track"><div class="z r"></div><div class="z a"></div><div class="z g"></div>'
            f'<span class="mk {status}" style="left:{MARKER_POS[status]}%"></span></div>'
            f'<div class="ra-labels">{labels}</div></div>'
            f'<div class="ra-reasons">{reasons}</div>',
            unsafe_allow_html=True,
        )
        c1, c2, _ = st.columns([1.15, 1.35, 2.5], gap="small")
        with c1:
            if st.button(t("res_btn_banks"), key="res_btn_banks", type="primary", use_container_width=True):
                on_banks()
        with c2:
            if st.button(t("res_btn_change"), key="res_btn_change", type="secondary", use_container_width=True):
                on_edit()


def render_numbers_card(safe_amt, loan_asked, emi, months, rate, interest, monthly_inc, exist_emi):
    left = max(0.0, monthly_inc - exist_emi - emi)
    old_pct = min(100.0, exist_emi / monthly_inc * 100.0) if monthly_inc > 0 else 0.0
    new_pct = min(100.0 - old_pct, emi / monthly_inc * 100.0) if monthly_inc > 0 else 0.0
    within = loan_asked <= safe_amt
    asked = t("res_n_safe_ok" if within else "res_n_safe_over", amt=format_inr(loan_asked))
    st.markdown(
        f'<div class="res-card">'
        f'<div class="res-h"><span class="res-num">1</span>{t("res_n_title")}</div>'
        f'<div class="res-sub">{t("res_n_sub")}</div>'
        f'<div class="res-nums">'
        f'<div class="nb g"><small>{t("res_n_safe")}</small><b>{format_inr(safe_amt)}</b><em class="{"" if within else "warn"}">{asked}</em></div>'
        f'<div class="nb"><small>{t("res_n_emi")}</small><b>{format_inr(emi)}</b><em>{t("res_n_emi_sub", m=months, r=f"{rate:.1f}")}</em></div>'
        f'<div class="nb"><small>{t("res_n_int")}</small><b>{format_inr(interest)}</b><em>{t("res_n_int_sub", amt=format_inr(loan_asked))}</em></div>'
        f'</div>'
        f'<div class="res-bar"><div style="width:{old_pct:.1f}%;background:#7A5A10"></div>'
        f'<div style="width:{new_pct:.1f}%;background:#E0A43A"></div><div style="flex:1;background:#D7EBC9"></div></div>'
        f'<div class="res-leg"><span><i style="background:#7A5A10"></i>{t("res_leg_old")} {format_inr(exist_emi)}</span>'
        f'<span><i style="background:#E0A43A"></i>{t("res_leg_new")} {format_inr(emi)}</span>'
        f'<span><i style="background:#D7EBC9"></i>{t("res_leg_keep", amt=format_inr(left))}</span></div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_banks_card(bank_results, on_all):
    def _rate(x):
        r = x.get("interest_rate_from")
        return r if r is not None else 99.0

    fits = sorted([x for x in bank_results if x.get("status") == "meets"], key=_rate)[:3]
    close = sorted([x for x in bank_results if x.get("status") == "close"], key=_rate)[:1]
    cards = ""
    for x in fits:
        r = x.get("interest_rate_from")
        rate_html = f'{r:.1f}%<small>{t("res_b_onwards")}</small>' if r is not None else f'<small>{t("res_b_rate_na")}</small>'
        cards += (
            f'<div class="bk"><div class="top"><b>{x["short_name"] or x["name"]}</b><span class="tag">{t("res_b_fits")}</span></div>'
            f'<div class="r">{rate_html}</div><p>{t("res_b_why")}</p></div>'
        )
    body = f'<div class="res-banks">{cards}</div>' if fits else f'<div class="res-empty">{t("res_b_none")}</div>'
    if close:
        c = close[0]
        body += (
            f'<div class="res-close"><div><b>{c["short_name"] or c["name"]} · {t("res_b_almost")}</b>'
            f'<p>{_first_gap(c)}</p></div><span class="ctag">{t("res_b_close")}</span></div>'
        )
    with st.container(key="res_banks"):
        st.markdown(
            f'<div class="res-h"><span class="res-num">2</span>{t("res_b_title")}</div>'
            f'<div class="res-sub">{t("res_b_sub")}</div>{body}',
            unsafe_allow_html=True,
        )
        if st.button(t("res_b_all", n=len(bank_results)), key="res_btn_all_banks", use_container_width=True):
            on_all()


def _tips(status, foir_pct, cibil_val, safe_amt, loan_asked, months):
    norm = normalize_cibil(cibil_val)
    tips = []
    if loan_asked > safe_amt and safe_amt > 0:
        tips.append((t("res_t_borrow", amt=format_inr(safe_amt)), t("res_t_borrow_sub")))
    if foir_pct > 40 and months < 60:
        tips.append((t("res_t_tenure", m=min(60, months + 12)), t("res_t_tenure_sub")))
    if norm in ("low", "average"):
        tips.append((t("res_t_cibil"), t("res_t_cibil_sub")))
    if norm == "no_history":
        tips.append((t("res_t_history"), t("res_t_history_sub")))
    tips.append((t("res_t_one"), t("res_t_one_sub")))
    if status == "good" and months < 48 and len(tips) < 2:
        tips.append((t("res_t_tenure", m=48), t("res_t_tenure_sub")))
    return tips[:3]


def render_improve_and_next(status, foir_pct, cibil_val, safe_amt, loan_asked, months, on_fixes, on_banks, on_save, on_plan):
    col_l, col_r = st.columns(2, gap="medium")
    with col_l:
        with st.container(key="res_improve"):
            title = t("res_i_title_good") if status == "good" else t("res_i_title_fix")
            items = "".join(
                f'<li><i>{n}</i><div><b>{a}</b><p>{b}</p></div></li>'
                for n, (a, b) in enumerate(_tips(status, foir_pct, cibil_val, safe_amt, loan_asked, months), 1)
            )
            st.markdown(
                f'<div class="res-h"><span class="res-num">3</span>{title}</div>'
                f'<div class="res-sub">{t("res_i_sub")}</div><ul class="res-list">{items}</ul>',
                unsafe_allow_html=True,
            )
            if st.button(t("res_i_more"), key="res_btn_fixes", type="tertiary"):
                on_fixes()
    with col_r:
        with st.container(key="res_next"):
            st.markdown(
                f'<div class="res-h"><span class="res-num">4</span>{t("res_x_title")}</div>'
                f'<div class="res-sub">{t("res_x_sub")}</div>',
                unsafe_allow_html=True,
            )
            steps = []
            if status != "good":
                steps.append((t("res_x_fix"), t("res_x_fix_btn"), "res_btn_plan", on_plan))
            steps += [
                (t("res_x_docs"), t("res_x_docs_btn"), "res_btn_docs", None),
                (t("res_x_compare"), t("res_x_compare_btn"), "res_btn_compare", on_banks),
                (t("res_x_save"), t("res_x_save_btn"), "res_btn_save", on_save),
            ]
            for n, (label, btn, key, fn) in enumerate(steps[:3], 1):
                st.markdown(f'<div class="res-step"><i>{n}</i><b>{label}</b></div>', unsafe_allow_html=True)
                if fn is None:
                    st.markdown(f'<a class="res-link" href="Guide" target="_self">{btn}</a>', unsafe_allow_html=True)
                elif st.button(btn, key=key, type="tertiary"):
                    fn()
