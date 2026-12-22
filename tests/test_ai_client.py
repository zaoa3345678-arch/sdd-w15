"""測試 AI 呼叫層（ai_client.py）。不連網、不需要真的 key。

執行：python -m pytest test_ai_client.py -v
"""
import pytest

from ai_client import make_fake_ask, make_groq_ask


def test_fake_ask_always_returns_same_reply():
    """假 AI：不論 prompt 是什麼，都回傳事先給的 reply。"""
    ask = make_fake_ask("Q: 問題\nA: 答案")

    assert ask("第一個 prompt") == "Q: 問題\nA: 答案"
    assert ask("完全不同的 prompt") == "Q: 問題\nA: 答案"


def test_groq_ask_without_key_raises_error(monkeypatch):
    """真 AI：沒有 GROQ_API_KEY 時，要丟出看得懂的錯誤。"""
    # 讓 load_dotenv 什麼都不做，避免讀到電腦裡真的 .env
    monkeypatch.setattr("dotenv.load_dotenv", lambda *args, **kwargs: False)
    monkeypatch.delenv("GROQ_API_KEY", raising=False)

    with pytest.raises(RuntimeError, match="GROQ_API_KEY"):
        make_groq_ask()
