"""測試介面層（app.py）。只測按鈕背後的 on_click，不開網頁、不連網。

執行：python -m pytest test_app.py -v
"""
import app
from ai_client import make_fake_ask


def test_on_click_shows_cards(monkeypatch):
    """正常情況：按下按鈕後，畫面要顯示完成訊息與卡片內容。"""
    # 把 app 取得 AI 的函式換成假的 AI
    fake_ask = make_fake_ask("Q: 什麼是分層架構？\nA: 把程式依職責分層。")
    monkeypatch.setattr(app, "get_ask", lambda: fake_ask)

    output = app.on_click("今天上課教分層架構", "基礎")

    assert output.startswith("【完成】")
    assert "什麼是分層架構？" in output
    assert "把程式依職責分層。" in output

# output1 is not defined.

def test_on_click_without_key_shows_message(monkeypatch):
    """沒有 key：畫面要顯示錯誤訊息，而不是讓程式當掉。"""
    def no_key():
        raise RuntimeError("找不到 GROQ_API_KEY")
    monkeypatch.setattr(app, "get_ask", no_key)

    output = app.on_click("今天上課教分層架構", "基礎")

    assert output.startswith("【無法處理】")
    assert "GROQ_API_KEY" in output
