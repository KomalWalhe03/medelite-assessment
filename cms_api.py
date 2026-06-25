import requests

def get_cms_facility_data(ccn_input):
    """
    Queries the official CMS Provider Data Catalog API.
    Fetches basic facility information and star ratings based on the CCN.
    """
    clean_ccn = str(ccn_input).strip()
    
    # Active CMS Provider Information API dataset endpoint
    url = "https://data.cms.gov/provider-data/api/1/datastore/query/4pq5-n9py/0"
    
    # Define query conditions to look up the specific CCN field
    params = {
        "conditions[0][property]": "cms_certification_number_ccn",
        "conditions[0][value]": clean_ccn,
        "conditions[0][operator]": "="
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            results = data.get("results", [])
            
            if results:
                facility = results[0]
                
                # Combine address fields for the location row
                address = facility.get("provider_address", "")
                city = facility.get("citytown", "")
                state_code = facility.get("state", "US")
                full_location = f"{address}, {city}, {state_code}".strip(", ")
                
                # Map CMS API fields to the format used by the app
                return {
                    "facility_name": facility.get("provider_name", "Unknown Facility Name"),
                    "location": full_location if full_location else "Address Not Found",
                    "state": state_code,
                    "certified_beds": facility.get("number_of_certified_beds", "0"),
                    "overall_rating": facility.get("overall_rating", "N/A"),
                    "health_inspection_rating": facility.get("health_inspection_rating", "N/A"),
                    "staffing_rating": facility.get("staffing_rating", "N/A"),
                    "quality_rating": facility.get("quality_measure_rating", "N/A"),
                    
                    # Hospitalization metrics are in a separate claims dataset
                    # Set to N/A here and documented as future work in README
                    "short_term_hospitalization": "N/A",
                    "str_national_avg_hospitalization": "N/A",
                    "str_state_avg_hospitalization": "N/A",
                    "short_term_ed_visit": "N/A",
                    "str_national_avg_ed": "N/A",
                    "str_state_avg_ed": "N/A",
                    "long_term_hospitalization": "N/A",
                    "lt_national_avg_hospitalization": "N/A",
                    "lt_state_avg_hospitalization": "N/A",
                    "long_term_ed_visit": "N/A",
                    "lt_national_avg_ed": "N/A",
                    "lt_state_avg_ed": "N/A"
                }
                
    except requests.RequestException:
        # Handle connection or timeout issues safely without crashing
        pass
        
    return {
        "facility_name": "Unknown Facility",
        "location": "Address Not Found",
        "state": "US",
        "certified_beds": "0",
        "overall_rating": "N/A",
        "health_inspection_rating": "N/A",
        "staffing_rating": "N/A",
        "quality_rating": "N/A",
        "short_term_hospitalization": "N/A",
        "str_national_avg_hospitalization": "N/A",
        "str_state_avg_hospitalization": "N/A",
        "short_term_ed_visit": "N/A",
        "str_national_avg_ed": "N/A",
        "str_state_avg_ed": "N/A",
        "long_term_hospitalization": "N/A",
        "lt_national_avg_hospitalization": "N/A",
        "lt_state_avg_hospitalization": "N/A",
        "long_term_ed_visit": "N/A",
        "lt_national_avg_ed": "N/A",
        "lt_state_avg_ed": "N/A"
    }