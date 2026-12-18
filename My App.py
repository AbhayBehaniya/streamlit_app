import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st 
import time 
import seaborn as sns 


st.set_page_config(page_title="Dashboard Creation",page_icon="📈",layout='wide')
st.title("Dashboard Creation")
st.subheader("This Helps You To Create DashBoard")
upload=st.sidebar.file_uploader("Upload_file",type=['csv'])
if upload is None:
    st.info("This file is not available")
    st.stop()
try :
    df=pd.read_csv(upload)
    st.write("File Uploaded")
except Exception as e:
    print(e)
    st.stop()
if df.empty:
    print("Your File is Empty")
else:
    st.success('Your File uploaded Successfully')
b=st.button('Next')
with st.spinner("....loading"):
    time.sleep(3)
    
    st.write("processing is started")
    col1,col2,col3,col4=st.columns(4)
    col1.metric("Total Rows",df.shape[0])
    col2.metric("Total Columns:",df.shape[1])
    col3.metric("Total Null Values:",df.isna().sum().sum())
    col4.metric("Total Null Values:",df.duplicated().sum())
    tab1,tab2,tab3,tab4=st.tabs([""
    "Overview 🕸️","Analysis 🔍","Dashboard 📉","Summary 🧾"])
    
    with tab1:
        
        
        rows=st.slider("select:",1,max(1,len(df)),min(5,len(df)))
        st.dataframe(df.head(rows))
        st.subheader("Data Types")
        data_t = df.dtypes.astype("str").reset_index()
        data_t.columns=["Columns"
                    ,"Data Types"]
        st.dataframe(data_t)
        st.info('This Page was Ended')


    with tab2 :
        st.subheader("Analysis Your Data")
        col=st.selectbox("Columns:",df.columns.to_list())
        if col:
            st.success(df[col].isna().sum())
        else:
            st.error(f"{col} have error")

        st.subheader("Statics 📈")
        st.write("Info",df.describe())

    with tab3:
        st.header("Visualization 📉")
        col=st.selectbox("Numeric_column", df.select_dtypes(include="number").columns.to_list())
        if col:
            df[col].dropna()
            data=sns.countplot(data=df,x=col)
            st.pyplot(data.figure)
    with tab4:
       
       with st.form("project_form"):
            st.header('Summary of the Project')

            project_Name = st.text_input("Enter Project Name")

            skills = st.multiselect(
            "Select Tools Used:",
            ['Python', 'SQL', 'PowerBI', 'Excel', 'Other']
            )
            source=st.text_input("Enter source Location or Link ")

            button = st.form_submit_button("Submit")
            with st.spinner("...Generating"):
                time.sleep(2)

                if button:
                    st.success(f"The project name is {project_Name} .The tools used are {skills}This project Have Total rows {df.shape[0]} and columns {df.shape[1]}.Data for this project is get from {source}")
                    st.write('Thank You ')