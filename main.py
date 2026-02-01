from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from pathlib import Path
import markdown

from services.eligibility_engine import check_eligibility
from services.scheme_service import (
    get_schemes_by_ids,
    get_scheme_description
)

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("form.html", {"request": request})

@app.post("/check-eligibility")
def check_eligibility_route(
    request: Request,
    age: int = Form(...),
    category: str = Form(...),          
    applicant_type: str = Form(...),    
    business_status: str = Form(...),   
    location: str = Form(...),          
    sector: str = Form(...),            
    education: str = Form(...), # Inputs: 'below_8', '8_pass', '10_pass', 'graduate'
    is_woman: str = Form("no"),         
    is_sc_st: str = Form("no")
):
    # ---------------------------------------------------------
    # 1. EDUCATION LEVEL MAPPING (Crucial for PMEGP)
    # ---------------------------------------------------------
    # We convert string inputs to a numeric 'level' for easier comparison (> or <)
    edu_map = {
        "below_8": 0,
        "8_pass": 1,
        "10_pass": 2,
        "graduate": 3
    }
    # Default to 0 if something goes wrong
    user_edu_level = edu_map.get(education, 0)

    # ---------------------------------------------------------
    # 2. LOGIC MAPPING
    # ---------------------------------------------------------
    is_ner_region = (location == "ner")
    is_existing = (business_status == "existing")
    
    if applicant_type == "msme" or is_existing:
        udyam_status = "true"
    else:
        udyam_status = "false"

    # Artisan Logic
    if sector in ["khadi", "coir", "handicraft", "agri"]:
        artisan_bool = "true"
    else:
        artisan_bool = "false"

    # Smart Filters
    if is_existing:
        innovation_bool = "true"
        export_bool = "true"
    else:
        innovation_bool = "false"
        export_bool = "false"

    if is_ner_region:
        region_code = "ner"
    else:
        region_code = "other"

    # ---------------------------------------------------------
    # 3. CONSTRUCT DATA PACKET
    # ---------------------------------------------------------
    user_data = {
        "age": age,
        "education_level": user_edu_level,       # NEW FIELD (0, 1, 2, or 3)
        "business_status": business_status,      
        "social_category": category,             
        "udyam_registered": udyam_status,        
        "enterprise_type": "micro",              
        "sector": sector,                        
        "region": region_code,                   
        "is_artisan": artisan_bool,              
        "innovation_interest": innovation_bool,  
        "export_interest": export_bool,          
        "previous_loan": "false"                 
    }

    # Execute Engine
    eligible_scheme_ids = check_eligibility(user_data)
    schemes = get_schemes_by_ids(eligible_scheme_ids)

    return templates.TemplateResponse(
        "eligible_schemes.html",
        {
            "request": request,
            "schemes": schemes
        }
    )

@app.get("/scheme/{scheme_id}")
def scheme_detail(request: Request, scheme_id: int):
    raw_content = get_scheme_description(scheme_id)
    html_content = markdown.markdown(raw_content)
    return templates.TemplateResponse(
        "scheme_detail.html",
        {
            "request": request,
            "content": html_content
        }
    )