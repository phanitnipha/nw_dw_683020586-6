import streamlit as st
import pandas as pd
import numpy as np
import duckdb
from pathlib import Path

st.set_page_config(page_title="คลังข้อมูล Northwind", layout="wide")
st.markdown(
    "<h1>Hello world: This is my first streamlit app: "
    "<span style='color:#E91E63;'>Miss Phanitnipha Samrankit</span>"
    "<br><span style='color:#2196F3;'>Id 683020586-6</span></h1>",
    unsafe_allow_html=True
)


DB_PATH = Path(__file__).resolve().parent / "northwind_dw.duckdb"
if not DB_PATH.exists():
    DB_PATH = Path("northwind_dw.duckdb")

con = duckdb.connect(str(DB_PATH), read_only=True)

st.title("คลังข้อมูล Northwind")
st.header("ตารางในคลังข้อมูล")


tables_df = con.execute("""
    SELECT 
        table_schema AS schema,
        table_name AS "table",
        table_type AS type
    FROM information_schema.tables
    WHERE table_schema IN ('raw', 'main_staging', 'main_warehouse', 'staging', 'warehouse')
    ORDER BY 
        CASE 
            WHEN table_schema = 'raw' THEN 1
            WHEN table_schema IN ('staging', 'main_staging') THEN 2
            ELSE 3
        END,
        table_name
""").df()

rows_list = []
cols_list = []
for _, r in tables_df.iterrows():
    sch, tbl = r["schema"], r["table"]
    row_cnt = con.execute(f'SELECT COUNT() FROM "{sch}"."{tbl}"').fetchone()[0]
    col_cnt = con.execute(f"""
        SELECT COUNT() FROM information_schema.columns 
        WHERE table_schema = '{sch}' AND table_name = '{tbl}'
    """).fetchone()[0]
    rows_list.append(row_cnt)
    cols_list.append(col_cnt)

tables_df["rows"] = rows_list
tables_df["columns"] = cols_list


tables_df["schema_display"] = tables_df["schema"].replace({
    "main_staging": "staging",
    "main_warehouse": "warehouse"
})


raw_count = len(tables_df[tables_df["schema_display"] == "raw"])
stg_count = len(tables_df[tables_df["schema_display"] == "staging"])
wh_count = len(tables_df[tables_df["schema_display"] == "warehouse"])


col1, col2, col3 = st.columns(3)
col1.metric("schema raw", f"{raw_count} ตาราง")
col2.metric("schema staging", f"{stg_count} ตาราง")
col3.metric("schema warehouse", f"{wh_count} ตาราง")


display_df = tables_df[["schema_display", "table", "type", "rows", "columns"]].rename(
    columns={"schema_display": "schema"}
)
st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True,
    height=(len(display_df) + 1) * 35 + 3
)

con.close()
