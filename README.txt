SMART CITY DASHBOARD - RUN INSTRUCTIONS

1. Install Python  
- Download from: https://www.python.org/downloads/  
- While installing, select "Add Python to PATH"

2. Install Required Libraries  
Open Command Prompt and run:
python -m pip install streamlit pandas plotly openpyxl

3. Project Setup  
- Keep all files in the same folder:
  - dashboard.py  
  - SM_Assignment_10_100 Cities of India Excel sheet.xlsx  
  - run_dashboard.bat  

4. Run Dashboard  
Option 1 (Recommended):
- Double click "run_dashboard.bat"

Option 2 (Manual):
- Open Command Prompt in folder  
- Run:
  python -m streamlit run dashboard.py  

5. Output  
- Dashboard will open automatically in browser
- If not, open the link shown in terminal (usually http://localhost:8501)
