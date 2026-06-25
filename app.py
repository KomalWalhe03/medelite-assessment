import streamlit as st
from cms_api import get_cms_facility_data
from pdf_generator import generate_facility_pdf

st.set_page_config(page_title="MedElite Facility Assessment Tool", layout="centered")

# Hardcoded corporate header guidelines from brief
st.title("INFINITE - Managed by MEDELITE")
st.subheader("FACILITY ASSESSMENT SNAPSHOT")

if "cms_data" not in st.session_state:
    st.session_state.cms_data = None

# Search Input
ccn = st.text_input("Enter CMS Certification Number (CCN)", value="686123")

if st.button("Fetch CMS Facility Data"):
    clean_ccn = ccn.strip()
    
    # Input field validation boundaries
    if not clean_ccn.isdigit():
        st.error("Invalid CCN. Please enter numbers only.")
        st.session_state.cms_data = None
        st.stop()
    elif len(clean_ccn) != 6:
        st.warning("Standard CMS Certification Numbers are exactly 6 digits long.")
        
    fetched_data = get_cms_facility_data(clean_ccn)
    if fetched_data["facility_name"] == "Unknown Facility":
        st.error("Facility not found in the CMS registry.")
        st.session_state.cms_data = None
    else:
        st.session_state.cms_data = fetched_data
        st.success("Facility data loaded successfully.")

# Display manual fields only if API fetch succeeds
if st.session_state.cms_data:
    st.markdown("---")
    st.write("### Internal Operational Inputs")
    
    st.text_input("Official CMS Legal Name", value=st.session_state.cms_data["facility_name"], disabled=True)
    facility_name_override = st.text_input("Facility Name Override (Optional)")
    
    emr = st.text_input("EMR System", value="PCC")
    current_census = st.number_input("Current Census", min_value=0, value=112)
    patient_type = st.text_input("Type of Patient", value="Long-term & Short-term")
    previous_coverage = st.selectbox("Previous Coverage from MedElite", ["Yes", "No"])
    provider_performance = st.text_input("Previous Provider Performance from MedElite (Patients/day)", value="About 30 patients/day")
    medical_coverage = st.text_input("Medical Coverage", value="Optometry, PCP, Podiatry")
    
    # Basic QA limit checking with specific type handling
    try:
        capacity = int(st.session_state.cms_data["certified_beds"])
    except (ValueError, TypeError):
        capacity = 0
        
    if capacity > 0 and current_census > capacity:
        st.warning(f"Warning: Current census ({current_census}) exceeds certified beds capacity ({capacity}).")
    else:
        st.success("Census data is within certified capacity bounds.")
        
    if st.button("Generate Executive PDF Report"):
        # Process manual name override choice
        final_name = facility_name_override.strip() if facility_name_override.strip() else st.session_state.cms_data["facility_name"]
        
        # Combine user inputs and API responses into a clear map
        report_payload = {
            "facility_name": final_name,
            "ccn": ccn.strip(),
            "emr": emr,
            "current_census": str(current_census),
            "patient_type": patient_type,
            "previous_coverage": previous_coverage,
            "provider_performance": provider_performance,
            "medical_coverage": medical_coverage,
            "state": st.session_state.cms_data.get("state", "US"),
            "certified_beds": str(capacity),
            "overall_rating": st.session_state.cms_data.get("overall_rating", "N/A"),
            "health_inspection_rating": st.session_state.cms_data.get("health_inspection_rating", "N/A"),
            "staffing_rating": st.session_state.cms_data.get("staffing_rating", "N/A"),
            "quality_rating": st.session_state.cms_data.get("quality_rating", "N/A"),
            "short_term_hospitalization": st.session_state.cms_data.get("short_term_hospitalization", "N/A"),
            "str_national_avg_hospitalization": st.session_state.cms_data.get("str_national_avg_hospitalization", "N/A"),
            "str_state_avg_hospitalization": st.session_state.cms_data.get("str_state_avg_hospitalization", "N/A"),
            "short_term_ed_visit": st.session_state.cms_data.get("short_term_ed_visit", "N/A"),
            "str_national_avg_ed": st.session_state.cms_data.get("str_national_avg_ed", "N/A"),
            "str_state_avg_ed": st.session_state.cms_data.get("str_state_avg_ed", "N/A"),
            "long_term_hospitalization": st.session_state.cms_data.get("long_term_hospitalization", "N/A"),
            "lt_national_avg_hospitalization": st.session_state.cms_data.get("lt_national_avg_hospitalization", "N/A"),
            "lt_state_avg_hospitalization": st.session_state.cms_data.get("lt_state_avg_hospitalization", "N/A"),
            "long_term_ed_visit": st.session_state.cms_data.get("long_term_ed_visit", "N/A"),
            "lt_national_avg_ed": st.session_state.cms_data.get("lt_national_avg_ed", "N/A"),
            "lt_state_avg_ed": st.session_state.cms_data.get("lt_state_avg_ed", "N/A"),
            "location": st.session_state.cms_data.get("location", "Address Not Found")
        }
        
        output_pdf_path = f"outputs/facility_{ccn.strip()}_snapshot.pdf"
        generate_facility_pdf(report_payload, output_pdf_path)
        
        st.success("Report generated successfully.")
        with open(output_pdf_path, "rb") as pdf_file:
            st.download_button(
                label="Download PDF Report",
                data=pdf_file,
                file_name=f"facility_{ccn.strip()}_snapshot.pdf",
                mime="application/pdf"
            )