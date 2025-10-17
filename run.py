import streamlit as st
import pandas as pd
import time

# --- MOCK FUNCTIONS (Replace with your actual model/API calls) ---

def mock_llm_analysis(age, drugs):
    """
    This is a mock function to simulate the analysis from your LLM.
    In your real application, you would replace this with calls to your
    Hugging Face model to get interactions, dosage advice, and alternatives.
    """
    # Simulate a network delay or model processing time
    time.sleep(2)

    interactions = []
    if "Warfarin" in drugs and "Aspirin" in drugs:
        interactions.append({
            "drugs": "Warfarin & Aspirin",
            "severity": "High",
            "description": "Increased risk of bleeding. Combination should be avoided unless medically necessary. Monitor INR closely."
        })
    if "Lisinopril" in drugs and "Ibuprofen" in drugs:
        interactions.append({
            "drugs": "Lisinopril & Ibuprofen",
            "severity": "Moderate",
            "description": "NSAIDs like Ibuprofen can reduce the blood pressure-lowering effects of ACE inhibitors like Lisinopril. Can also increase risk of kidney problems."
        })
    if not interactions:
         interactions.append({
            "drugs": "N/A",
            "severity": "Low",
            "description": "No significant interactions were found among the selected drugs based on our database. Always consult with a healthcare professional."
        })


    # Simulate age-based dosage warnings
    dosage_warnings = []
    if age > 65 and "Metformin" in drugs:
        dosage_warnings.append(
            "For patients over 65, renal function should be monitored carefully when taking Metformin. Dosage adjustments may be necessary."
        )
    if not dosage_warnings:
        dosage_warnings.append("Standard dosages are likely appropriate, but a pharmacist or doctor should confirm based on the patient's full medical history.")


    # Simulate finding alternatives
    alternatives = []
    if "Ibuprofen" in drugs and age > 60:
        alternatives.append({
            "original_drug": "Ibuprofen",
            "alternative": "Acetaminophen (Tylenol)",
            "reason": "Acetaminophen is often preferred for pain relief in older adults as it has a lower risk of causing gastrointestinal bleeding compared to NSAIDs like Ibuprofen."
        })
    if not alternatives:
        alternatives.append({
            "original_drug": "N/A",
            "alternative": "N/A",
            "reason": "No immediate alternatives are suggested based on the inputs. The current medication list appears appropriate for the patient's age."
        })

    return interactions, dosage_warnings, alternatives

# --- STREAMLIT UI CONFIGURATION ---

st.set_page_config(
    page_title="Drug Interaction Analyzer",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- APP HEADER ---

st.title("💊 Drug Interaction & Safety Analyzer")
st.markdown("""
This tool provides a preliminary analysis of potential drug interactions, offers dosage considerations,
and suggests safer medication alternatives based on patient age and medication list.
**Disclaimer:** This is not a substitute for professional medical advice.
""")

# --- SIDEBAR INPUTS ---

with st.sidebar:
    st.header("Patient Details")

    # A list of common drugs for easy selection
    available_drugs = sorted([
        "Lisinopril", "Amlodipine", "Metformin", "Simvastatin", "Atorvastatin",
        "Levothyroxine", "Omeprazole", "Losartan", "Gabapentin", "Hydrochlorothiazide",
        "Warfarin", "Aspirin", "Ibuprofen", "Acetaminophen", "Sertraline"
    ])

    age = st.number_input("Enter Patient's Age", min_value=1, max_value=120, value=50, step=1)
    selected_drugs = st.multiselect(
        "Enter Current Medications",
        options=available_drugs,
        help="Select all medications the patient is currently taking."
    )

    analyze_button = st.button("Analyze Drug Safety", use_container_width=True)

# --- MAIN PANEL (RESULTS) ---

if analyze_button:
    if not selected_drugs:
        st.error("Please select at least one medication to analyze.")
    elif age <= 0:
        st.error("Please enter a valid age.")
    else:
        with st.spinner('Analyzing interactions with AI model...'):
            # This is where you would call your actual model
            interactions, dosage_warnings, alternatives = mock_llm_analysis(age, selected_drugs)

        st.success("Analysis Complete!")

        # Display results in tabs for better organization
        tab1, tab2, tab3 = st.tabs(["**🚨 Interaction Analysis**", "**📝 Dosage & Age Considerations**", "**✅ Safe Alternatives**"])

        with tab1:
            st.subheader("Potential Drug-Drug Interactions")
            for interaction in interactions:
                if interaction['severity'] == "High":
                    st.error(f"**{interaction['drugs']} ({interaction['severity']} Risk)**", icon="🔥")
                elif interaction['severity'] == "Moderate":
                    st.warning(f"**{interaction['drugs']} ({interaction['severity']} Risk)**", icon="⚠️")
                else:
                    st.info(f"**{interaction['drugs']} ({interaction['severity']} Risk)**", icon="ℹ️")
                st.write(interaction['description'])
                st.markdown("---")


        with tab2:
            st.subheader(f"Dosage Considerations for Age: {age}")
            for warning in dosage_warnings:
                st.info(warning, icon="👵")

        with tab3:
            st.subheader("Suggested Alternative Medications")
            df_alternatives = pd.DataFrame(alternatives)
            st.dataframe(
                df_alternatives,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "original_drug": st.column_config.TextColumn("Original Drug"),
                    "alternative": st.column_config.TextColumn("Suggested Alternative"),
                    "reason": st.column_config.TextColumn("Reason for Suggestion", width="large")
                }
            )
else:
    st.info("Please enter patient details in the sidebar and click 'Analyze' to see the results.")
