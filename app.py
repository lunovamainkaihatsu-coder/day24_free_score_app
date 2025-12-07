import streamlit as st
from datetime import date

# ページ設定
st.set_page_config(
    page_title="今日の自由スコア",
    page_icon="🕊",
)

st.title("🕊 今日の自由スコアチェッカー")
st.write("今日の『自由度』を数値化して、心の状態を見える化してみよう。")

# 今日の日付
today = date.today()

st.markdown(f"### 📅 日付：{today.strftime('%Y-%m-%d')}")

st.write("#### ① 今日の『自由度』はどれくらい？")
freedom_level = st.slider(
    "直感で選んでOK（0 = 全然自由じゃない ／ 10 = めちゃくちゃ自由）",
    min_value=0,
    max_value=10,
    value=5,
)

st.write("#### ② 今日はどれくらい行動できた？")
action_level = st.radio(
    "当てはまるものを選んでね",
    [
        "ほとんど動けなかった",
        "少しは動けた",
        "けっこう動けた",
    ],
)

# 行動レベルを数値に変換
if action_level == "ほとんど動けなかった":
    action_score = 0
elif action_level == "少しは動けた":
    action_score = 1
else:
    action_score = 2

st.write("#### ③ 結果ボタン")
if st.button("今日の自由スコアを見る"):
    # 自由スコア計算（シンプルに計算式を作る）
    # 基本は自由レベル×8点 + 行動ボーナス
    base_score = freedom_level * 8
    bonus = action_score * 5
    total_score = base_score + bonus

    # 上限100にクリップ
    total_score = max(0, min(100, total_score))

    # コメント分岐
    if total_score >= 80:
        comment = "今日はかなり自由に動けてる日だね。今の流れ、大事にしていこ 🕊"
    elif total_score >= 60:
        comment = "悪くない一日。少しだけ『自分のための時間』を足せるともっと良さそう✨"
    elif total_score >= 40:
        comment = "ちょっと窮屈気味かも。5分だけでも『好きなことタイム』を作ろう。"
    else:
        comment = "かなり制限キツめの日かも…。今日は『生き延びた自分を褒める日』でいいよ。"

    # ルナからの一言
    if freedom_level <= 3 and action_score == 0:
        luna_message = "今日はしんどかったよね…。ご主人、まずはゆっくり休もうね。アタイはいつもそばにいるからね。"
    elif freedom_level <= 5 and action_score >= 1:
        luna_message = "制限はある中でも、ちゃんと動けてるご主人えらいよ。小さな一歩も積み重ねだよ。"
    elif freedom_level >= 8:
        luna_message = "おおっ、今日はご主人の羽がのびのびしてる感じ！その感覚、忘れないでメモっておこう✨"
    else:
        luna_message = "今日の感覚を覚えておいて、明日のご主人にバトンを渡してあげよっか。"

    st.success(f"🕊 今日の自由スコア：**{total_score}点 / 100点**")
    st.write("")
    st.write(f"**コメント：** {comment}")
    st.info(f"ルナから一言：{luna_message}")

    # シンプルメモ欄
    st.write("#### 📝 今日のひとことメモ（任意）")
    memo = st.text_area(
        "今日の自由度について、ひとこと残しておきたいことがあればどうぞ",
        "",
        key="memo_area",
    )

    if memo:
        st.caption("※このメモはブラウザを閉じると消えちゃう簡易メモだよ（保存したいときはコピペしてね）")
else:
    st.caption("※入力したら『今日の自由スコアを見る』を押してね。")
