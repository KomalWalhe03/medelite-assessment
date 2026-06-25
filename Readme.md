# MedElite Facility Assessment Report Tool

## Project Overview
This application streamlines facility assessment workflows for skilled nursing facilities. It retrieves facility information from the CMS Provider Data Catalog using a CMS Certification Number (CCN), combines it with operational inputs, and generates a structured PDF assessment report.

## Features

- Retrieve facility information from the CMS Provider Data Catalog
- Search facilities using a CMS Certification Number (CCN)
- Display facility location, certified beds, and CMS ratings
- Validate current census against certified bed capacity
- Allow optional facility name overrides
- Generate downloadable PDF assessment reports
- Include Medicare Care Compare profile links in reports

## Tech Stack

- Streamlit
- Requests
- ReportLab

## Project Structure

```
project/
│
├── app.py
├── cms_api.py
├── pdf_generator.py
├── requirements.txt
├── README.md
├── .gitignore
└── outputs/
```

## Installation

1. Clone the repository

```bash
git clone <repository-url>
cd <repository-folder>
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

## Running Locally

```bash
streamlit run app.py
```

The application will open in your browser.

## Deployment

This project can be deployed directly using Streamlit Community Cloud.

Repository requirements:

- app.py at the repository root
- requirements.txt at the repository root

## Notes

- Facility information is retrieved from the CMS Provider Data Catalog.
- Hospitalization and emergency department metrics are currently displayed as "N/A" because they are not included in the CMS dataset used by this application.