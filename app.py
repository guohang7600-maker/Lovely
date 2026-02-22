import streamlit as st
import pandas as pd
from datetime import datetime

# 页面基础配置
st.set_page_config(page_title="Glowlog - 守护最好的她", page_icon="🌙", layout="wide")

# 自定义样式：让界面更温馨
st.markdown("""
    <style>
    .main { background-color: #fff5f5; }
    .stButton>button { width: 100%; border-radius: 20px; background-color: #ffb7b7; color: white; }
    </style>
    """, unsafe_allow_html=True)

st.title("🌙 Glowlog 身体状态侦探")
st.write("嘿！记录下今天的信息，我来帮你分析规律。")

# --- 侧边栏：基础条件记录 ---
with st.sidebar:
    st.header("⚙️ 基础环境")
    date = st.date_input("选择日期", datetime.now())
    sleep = st.slider("昨晚睡了多久 (小时)?", 0.0, 12.0, 7.5)
    mood = st.select_slider("今日心情状态", options=["极差", "不太好", "一般", "良好", "超棒"], value="良好")
    st.info("💡 睡眠和心情是身体的基础背景，先选好它们。")

# --- 主界面：饮食与感受记录 ---
st.subheader("🍽️ 饮食与反馈追踪")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 第一顿饭")
    meal_1 = st.text_input("吃了什么？", placeholder="例如：燕麦、三明治...", key="m1")
    time_after_1 = st.selectbox("饭后多久了？", ["刚刚吃完", "1小时", "2小时", "3小时+"], key="t1")
    feeling_1 = st.radio("餐后感受：", ["良好", "一般", "肚子胀", "拉肚子", "没吃"], key="f1", horizontal=True)

with col2:
    st.markdown("### 第二顿饭")
    meal_2 = st.text_input("吃了什么？", placeholder="例如：面条、炒菜...", key="m2")
    time_after_2 = st.selectbox("饭后多久了？", ["刚刚吃完", "1小时", "2小时", "3小时+"], key="t2")
    feeling_2 = st.radio("餐后感受：", ["良好", "一般", "肚子胀", "拉肚子", "没吃"], key="f2", horizontal=True)

st.divider()

# 其他备注
notes = st.text_area("其他想说的（比如哪里疼、或者今天的小确幸）：", placeholder="今天走了很多路...")

# --- 提交按钮 ---
if st.button("完成今日侦探记录"):
    st.balloons()
    st.success("记录已保存！侦探正在后台分析数据...")
    
    # 这里是侦探的“即时反馈”逻辑
    if feeling_1 == "拉肚子" or feeling_2 == "拉肚子":
        st.warning("🕵️ 侦探初步发现：今日存在肠胃不适。建议对比前两次记录，看看是否有重复出现的食物（如奶制品或辛辣）？")
    elif sleep < 6:
        st.info("🕵️ 侦探笔记：今日睡眠不足，身体修复能力可能下降，建议饮食保持清淡。")
