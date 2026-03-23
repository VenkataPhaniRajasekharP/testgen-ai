import streamlit as st
import pandas as pd
import json
import io
from generator import generate_test_cases
from docx import Document

st.set_page_config(
    page_title="TestGen AI",
    layout="wide",
    page_icon="🧪"
)

with st.sidebar:
    st.title("🧪 TestGen AI")
    st.markdown("### AI-powered Test Case Generator")

    st.markdown("---")

    st.write("### Features:")
    st.write("✅ Manual Test Cases")
    st.write("✅ API Test Cases")
    st.write("✅ Excel Export")
    st.write("✅ Smart Priority")

    st.markdown("---")
    st.info("Built for You 🚀")

def assign_priority(df):
    def get_priority(scenario):
        scenario = str(scenario).lower()

        if any(word in scenario for word in ["login", "payment", "transaction", "auth"]):
            return "High"
        elif any(word in scenario for word in ["validation", "error", "invalid", "empty"]):
            return "Medium"
        else:
            return "Low"

    df["Priority"] = df["Scenario"].apply(get_priority)
    return df

def convert_df_to_excel(df):
    output = io.BytesIO()
    
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='TestCases')
    
    return output.getvalue()

def read_docx(file):
    doc = Document(file)
    text = "\n".join([para.text for para in doc.paragraphs])
    return text

st.title("🧪 TestGen AI")
st.caption("Generate Manual & API Test Cases instantly using AI")
requirement = ""
api_name = ""
method = ""
endpoint = ""
request_body = ""

st.markdown("## Generate Test Cases")
tab1, tab2 = st.tabs(["🧪 Manual Testing", "🔗 API Testing"])

with tab1:
    st.subheader("Manual Test Case Generator")

    uploaded_file = st.file_uploader("Upload Requirement Document (.docx)", type=["docx"])

    requirement = ""

    if uploaded_file is not None:
        requirement = read_docx(uploaded_file)
        st.success("Document uploaded successfully!")

    requirement = st.text_area("Enter Requirement", value=requirement, height=200)
    
with tab2:
    st.subheader("API Test Case Generator")

    api_name = st.text_input("API Name (e.g., Login API)")
    method = st.selectbox("Method", ["GET", "POST", "PUT", "DELETE"])
    endpoint = st.text_input("Endpoint URL")
    request_body = st.text_area("Request Body (JSON)")
# Generate
if st.button("🚀 Generate Test Cases"):
    if requirement or api_name:
        data = generate_test_cases(
    requirement,
    api_name,
    method,
    endpoint,
    request_body
)

        try:
            clean_data = data.strip()

            if clean_data.startswith("```"):
                clean_data = clean_data.split("```")[1]

            start = clean_data.find("[")
            end = clean_data.rfind("]") + 1
            clean_data = clean_data[start:end]

            json_data = json.loads(clean_data)
            df = pd.DataFrame(json_data)
            df = assign_priority(df)

            st.dataframe(df)
            st.markdown("---")
            st.write("Rows:", len(df))
            excel_data = convert_df_to_excel(df)

            st.download_button(
                label="📥 Download Test Cases as Excel",
                data=excel_data,
                file_name="test_cases.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
        except Exception as e:
            st.error("Failed to parse response. Showing raw output below:")
            st.text_area("Raw Output", data, height=400)

    else:
        st.warning("Please enter requirement")