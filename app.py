import sqlite3
from pathlib import Path
import pandas as pd
import streamlit as st
DB=Path(__file__).with_name("app.db")
def run(sql, params=()):
    with sqlite3.connect(DB) as conn:
        conn.execute(sql,params)
def read(sql, params=()):
    with sqlite3.connect(DB) as conn:
        return pd.read_sql_query(sql,conn,params=params)
run('CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY, name TEXT NOT NULL, course TEXT NOT NULL, marks REAL NOT NULL)')
st.title("Student Management System")
with st.form("add"):
    name=st.text_input("Name")
    course=st.text_input("Course")
    marks=st.number_input("Marks",0.0,100.0)
    if st.form_submit_button("Add student"):
        if name.strip() and course.strip(): run("INSERT INTO students(name,course,marks) VALUES(?,?,?)",(name.strip(),course.strip(),marks)); st.success("Added")
        else: st.error("Enter name and course")
search=st.text_input("Search name")
rows=read("SELECT * FROM students WHERE name LIKE ? ORDER BY id",('%'+search+'%',))
st.dataframe(rows)
if not rows.empty:
    selected=st.selectbox("Student ID",rows.id.tolist())
    row=rows[rows.id==selected].iloc[0]
    with st.form("edit"):
        n=st.text_input("Updated name",row['name'])
        c=st.text_input("Updated course",row['course'])
        m=st.number_input("Updated marks",0.0,100.0,float(row['marks']))
        if st.form_submit_button("Update") and n.strip() and c.strip():
            run("UPDATE students SET name=?,course=?,marks=? WHERE id=?",(n,c,m,int(selected))); st.rerun()
    if st.button("Delete selected student"):
        run("DELETE FROM students WHERE id=?",(int(selected),)); st.rerun()
