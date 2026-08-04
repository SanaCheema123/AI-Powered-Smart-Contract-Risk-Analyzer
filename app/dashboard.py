import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

from modules.document_loader import load_text
from modules.risk_engine import analyze_contract
from modules.report_generator import create_report



st.set_page_config(
    page_title="Smart Contract Risk Analyzer",
    page_icon="⚖️",
    layout="wide"
)



# ================= CSS =================


st.markdown("""

<style>


[data-testid="stSidebar"]{

background:#081426;

}


[data-testid="stSidebar"] *{

color:white;

}


.title{

font-size:38px;
font-weight:800;
color:#111827;

}


.card{

background:white;
padding:20px;
border-radius:15px;
box-shadow:0 5px 20px #ddd;

}


</style>

""",
unsafe_allow_html=True)



# ================= SIDEBAR =================


with st.sidebar:


    st.title("⚖️ Smart Contract")

    st.subheader("Risk Analyzer")

    st.write(
    "AI Legal Intelligence Platform"
    )


    menu=st.radio(

        "Navigation",

        [

        "Dashboard",
        "Upload Contract",
        "Contracts",
        "Risk Analysis",
        "Clause Library",
        "Risk Alerts",
        "Analytics",
        "Reports",
        "Settings"

        ]

    )




# ================= DASHBOARD =================


if menu=="Dashboard":


    st.markdown(
    """
    <div class="title">

    Dashboard Overview

    </div>

    AI-powered contract risk analysis system

    """,
    unsafe_allow_html=True
    )


    c1,c2,c3,c4=st.columns(4)



    values=[

    ("📄 Total Contracts","24"),

    ("✅ Completed","18"),

    ("⚠ High Risk","7"),

    ("📈 Avg Risk","72%")

    ]


    for col,item in zip(
        [c1,c2,c3,c4],
        values
    ):


        with col:

            st.markdown(

            f"""

            <div class="card">

            <h4>{item[0]}</h4>

            <h1>{item[1]}</h1>


            </div>

            """,

            unsafe_allow_html=True

            )



    st.divider()



    col1,col2=st.columns(2)



    with col1:


        gauge=go.Figure(

        go.Indicator(

        mode="gauge+number",

        value=72,

        title={
        "text":"Risk Score"
        }

        )

        )


        st.plotly_chart(
            gauge,
            width="stretch"
        )



    with col2:


        df=pd.DataFrame({

        "Risk":[
        "High",
        "Medium",
        "Low"
        ],

        "Count":[
        7,
        8,
        6
        ]

        })


        fig=px.pie(

        df,

        names="Risk",

        values="Count"

        )


        st.plotly_chart(
            fig,
            width="stretch"
        )




# ================= UPLOAD =================


elif menu=="Upload Contract":


    st.title(
    "📄 Upload Contract"
    )


    file=st.file_uploader(

    "Upload Contract",

    type=[
    "txt",
    "pdf",
    "docx"
    ]

    )


    if file:


        if st.button(
        "Analyze Contract"
        ):


            text=load_text(file)


            result=analyze_contract(text)



            st.metric(

            "Risk Score",

            f"{result['score']}%"

            )


            st.subheader(
            "Detected Risks"
            )


            for x in result["risks"]:

                st.error(x)



            st.subheader(
            "Recommendations"
            )


            for x in result["recommendations"]:

                st.success(x)



            pdf=create_report(result)



            with open(pdf,"rb") as f:

                st.download_button(

                "Download Report",

                f,

                "risk_report.pdf",

                mime="application/pdf"

                )





# ================= CONTRACTS =================


elif menu=="Contracts":


    st.title(
    "📁 Contract History"
    )


    df=pd.DataFrame({

    "Contract":[

    "Vendor Agreement",

    "NDA",

    "Employment Contract"

    ],


    "Risk":[

    "95%",

    "45%",

    "30%"

    ],


    "Status":[

    "High",

    "Medium",

    "Low"

    ]

    })


    st.dataframe(
        df,
        width="stretch"
    )




# ================= RISK ANALYSIS =================


elif menu=="Risk Analysis":


    st.title(
    "⚠ Risk Analysis"
    )


    risk=pd.DataFrame({

    "Clause":[

    "Liability",

    "Termination",

    "Payment",

    "Privacy"

    ],

    "Score":[

    95,

    80,

    70,

    60

    ]

    })


    fig=px.bar(

    risk,

    x="Clause",

    y="Score"

    )


    st.plotly_chart(
        fig,
        width="stretch"
    )




# ================= CLAUSE LIBRARY =================


elif menu=="Clause Library":


    st.title(
    "📚 Clause Library"
    )


    st.table(

    pd.DataFrame({

    "Clause":[

    "Liability",

    "Termination",

    "Confidentiality",

    "Payment"

    ],


    "Purpose":[

    "Limits damages",

    "Defines exit",

    "Protects data",

    "Defines payment"

    ]

    })

    )





# ================= ALERTS =================


elif menu=="Risk Alerts":


    st.title(
    "🚨 Risk Alerts"
    )


    st.error(
    "Unlimited liability detected"
    )

    st.warning(
    "Termination clause missing"
    )

    st.info(
    "Payment terms require review"
    )




# ================= ANALYTICS =================


elif menu=="Analytics":


    st.title(
    "📊 Analytics"
    )


    st.line_chart(

    pd.DataFrame({

    "Month":[
    "Jan",
    "Feb",
    "Mar",
    "Apr"
    ],

    "Contracts":[
    5,
    15,
    22,
    30
    ]

    }).set_index("Month")

    )




# ================= REPORTS =================


elif menu=="Reports":


    st.title(
    "📑 Reports"
    )


    st.success(
    "Generated reports available here."
    )




# ================= SETTINGS =================


elif menu=="Settings":


    st.title(
    "⚙ Settings"
    )


    st.checkbox(
    "Enable Explainable AI",
    value=True
    )


    st.checkbox(
    "Save History",
    value=True
    )