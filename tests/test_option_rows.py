"""2026-11-29 실측 사고 직전: 주문서 'N원 결제하기' 버튼을 옵션 행으로 오인해 눌렀다 — 다시는 옵션으로 보지 않아야 한다."""
import xml.etree.ElementTree as ET

import threads_buy as tb


def tree(*nodes):
    root = ET.Element("hierarchy")
    for cls, text, bounds, rid in nodes:
        ET.SubElement(root, "node", {"class": cls, "text": text, "bounds": bounds, "resource-id": rid, "content-desc": ""})
    return root


def test_pay_button_is_not_option():
    t = tree(("android.widget.Button", "27,460원 결제하기", "[39,2058][1040,2196]", ""))
    assert tb.option_rows(t) == []


def test_order_sheet_has_no_options():
    t = tree(("android.widget.TextView", "1(김건엽)", "[39,260][300,320]", "addrSummaryName"),
             ("android.widget.Button", "옵션A 옵션A 10% 16,200원", "[84,1300][995,1450]", ""))
    assert tb.option_rows(t) == []


def test_real_option_row_still_found():
    t = tree(("android.widget.Button", "옵션A 옵션A 10% 16,200원", "[84,1300][995,1450]", ""))
    assert len(tb.option_rows(t)) == 1
