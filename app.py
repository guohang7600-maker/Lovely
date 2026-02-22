import streamlit as st
import pandas as pd
from datetime import datetime

# 页面基础配置
st.set_page_config(page_title="Glowlog - 守护最好的她", page_icon="🌙")

st.title("🌙 Glowlog 身体状态侦探")
st.write("嘿！记录下今天的信息，我来帮你分析规律。")

# --- 记录区 ---
with st.form("log_form"):
    st.subheader("📋 今日打卡")
    
    # 饮食录入
    food = st.text_input("吃了什么？", placeholder="例如：炸鸡、面条、牛奶...")
    
    # 睡眠滑动条
    sleep = st.slider("昨晚睡了多久 (小时)", 0.0, 12.0, 7.5)
    
    # 状态勾选
    st.write("身体反馈：")
    col1, col2 = st.columns(2)
    with col1:
        is_diarrhea = st.checkbox("有拉肚子 🚽")
    with col2:
        is_bad_mood = st.checkbox("心情不好 ☁️")
        
    comment = st.text_area("其他想说的（比如哪里疼）")
    
    submit = st.form_submit_button("记录并分析")

# --- 保存与反馈 ---
if submit:
    st.balloons() # 庆祝一下
    st.success("记录成功！")
    
    # 展示刚记录的数据（后续我们会教你如何永久保存）
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    st.info(f"系统已存入：{now} | 食物：{food} | 睡眠：{sleep}h")
    
    # 简单的逻辑判断（AI 介入的前奏）
    if "鸡" in food and is_diarrhea:
        st.warning("🕵️ 侦探发现：这已经不是第一次吃鸡后不舒服了，建议关注炸鸡外的裹粉（麸质）。")
