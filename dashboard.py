import streamlit as st
import pandas as pd
import sqlite3
import time

st.title("即時溫濕度監控儀表板")

placeholder = st.empty() # 建立一個佔位符用於動態更新

while True:
    with placeholder.container():
        # 讀取資料庫
        conn = sqlite3.connect('aiotdb.db')
        df = pd.read_sql_query("SELECT * FROM sensors ORDER BY id DESC LIMIT 20", conn)
        conn.close()

        if not df.empty:
            # 顯示最新數值
            col1, col2 = st.columns(2)
            col1.metric("最新溫度", f"{df['temperature'].iloc[0]} °C")
            col2.metric("最新濕度", f"{df['humidity'].iloc[0]} %")

            # 劃出動態折線圖
            st.subheader("最近 20 筆數據趨勢")
            st.line_chart(df.set_index('timestamp')[['temperature', 'humidity']])
            
            # 顯示原始資料表
            st.dataframe(df)

    time.sleep(2) # 每 2 秒刷新一次介面