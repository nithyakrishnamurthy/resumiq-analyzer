# analyze.py - real analysis. Every number below comes from the resume text.
import re

SKILLS = ["python","java","c++","c","javascript","typescript","html","css","react","node.js","flask","django",
  "sql","mysql","sqlite","mongodb","git","github","docker","linux","machine learning","deep learning","nlp",
  "pandas","numpy","tensorflow","aws","rest api","data structures","algorithms","oop","figma","excel","power bi","tableau"]

SECTIONS = {
  "education":  r"education|academic",
  "skills":     r"skills|technologies|technical",
  "projects":   r"projects?",
  "experience": r"experience|internship|employment|work history",
}

def has_term(text, term):
    # whole-word match, so "c" does not match inside "science"
    return re.search(r"(?<![a-z0-9+#.])" + re.escape(term) + r"(?![a-z0-9+#])", text) is not None

def find_skills(text):
    t = text.lower()
    return [s for s in SKILLS if has_term(t, s)]

def find_sections(text):
    found = {}
    for name, pattern in SECTIONS.items():
        # a heading = a short line that matches the section word
        found[name] = any(len(l.strip()) < 40 and re.search(pattern, l.lower())
                          for l in text.splitlines())
    return found

def analyze(text, job_desc=""):
    sections = find_sections(text)
    skills = find_skills(text)
    has_email = bool(re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text))
    has_phone = bool(re.search(r"\+?\d[\d\s-]{8,}\d", text))
    words = len(text.split())
    numbers = len(re.findall(r"\d+\s?%|\b\d{2,}\b", text))

    # Explainable score: each part has a max, a points value and a reason.
    parts = []
    sec_pts = 10 * sum(sections.values())
    missing = [s for s, ok in sections.items() if not ok]
    parts.append(("Sections", sec_pts, 40, "Found all 4 sections." if not missing else "Missing heading: " + ", ".join(missing) + "."))
    sk_pts = min(len(skills), 10) * 2
    parts.append(("Skills", sk_pts, 20, f"{len(skills)} known skills found (2 points each, up to 10)."))
    ct_pts = (8 if has_email else 0) + (7 if has_phone else 0)
    parts.append(("Contact details", ct_pts, 15, f"Email {'found' if has_email else 'not found'}, phone {'found' if has_phone else 'not found'}."))
    ln_pts = 10 if 250 <= words <= 900 else 5 if words >= 120 else 0
    parts.append(("Length", ln_pts, 10, f"{words} words. Best range is 250 to 900."))
    nm_pts = min(numbers, 3) * 5
    parts.append(("Measurable results", nm_pts, 15, f"{numbers} numbers or percentages found. 3 or more earns full points."))
    score = sum(p[1] for p in parts)

    tips = []
    if missing: tips.append(f"Add clear headings for: {', '.join(missing)}.")
    if not has_email: tips.append("Add your email address at the top.")
    if not has_phone: tips.append("Add a phone number.")
    if len(skills) < 6: tips.append("List more technical skills you actually have.")
    if numbers < 3: tips.append("Add numbers to your projects, e.g. 'reduced load time by 30%'.")
    if words < 250: tips.append("Resume looks short. Describe projects in more detail.")
    if words > 900: tips.append("Resume looks long. Aim for one or two pages.")

    # Job description match: skills named in the job post vs. skills in the resume.
    match = None
    if job_desc.strip():
        jd_skills = find_skills(job_desc)
        if jd_skills:
            hit = [s for s in jd_skills if s in skills]
            match = {"percent": round(100 * len(hit) / len(jd_skills)),
                     "matched": hit, "missing": [s for s in jd_skills if s not in skills],
                     "total": len(jd_skills)}
            if match["missing"]:
                tips.append("Add these job keywords if you have them: " + ", ".join(match["missing"]) + ".")
        else:
            match = {"percent": None, "matched": [], "missing": [], "total": 0}

    return {"score": score, "parts": parts, "skills": skills, "sections": sections,
            "words": words, "match": match, "tips": tips}
