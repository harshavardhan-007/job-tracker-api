def job_schema(company, role, status="Applied", notes=""):
    return {
        "company": company,
        "role": role,
        "status": status,
        "notes": notes
    }