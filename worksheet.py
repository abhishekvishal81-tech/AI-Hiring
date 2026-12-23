"""Fictional evidence worksheet. No candidate rankings or hiring decisions."""
import re
SAMPLES={
 "Demo profile A":"Built Excel dashboards for a fictional retail pilot.\nCreated SQL queries to join sales tables.\nDocumented weekly reporting and Power BI charts.",
 "Demo profile B":"Prepared financial statements for a simulated business.\nUsed Excel for cost analysis.\nPracticed Python and data visualization in coursework.",
}
ROLES={
 "Demo Business Analyst":["Excel","SQL","Power BI","Stakeholder communication"],
 "Demo Finance Analyst":["Excel","Financial statements","Cost analysis","Forecasting"],
}

def evidence_worksheet(text,requirements):
    rows=[]
    for requirement in requirements:
        term=str(requirement).strip()
        if not term: continue
        pattern=re.compile(r"(?<!\w)"+re.escape(term)+r"(?!\w)",re.I)
        matches=[(i,line.strip()) for i,line in enumerate(text.splitlines(),1) if pattern.search(line)]
        rows.append({
          "Requirement":term,
          "Text evidence": "Mention found" if matches else "Not found in sample",
          "Excerpt": " | ".join(f"Line {i}: {line}" for i,line in matches) if matches else "No exact phrase found; ask for context.",
          "Interview prompt": f"Can you describe a specific example of working with {term}, or related experience?"
        })
    return rows
