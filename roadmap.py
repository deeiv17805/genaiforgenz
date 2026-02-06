def infer_job_context(job_desc):
    jd = job_desc.lower()
    if any(k in jd for k in ["analyst", "data", "analysis"]):
        return "analyst"
    if any(k in jd for k in ["developer", "engineer", "software"]):
        return "developer"
    if any(k in jd for k in ["manager", "lead", "leadership"]):
        return "manager"
    return "general"


def infer_skill_type(skill):
    soft = ["communication", "leadership", "team", "time", "problem"]
    tools = ["excel", "tableau", "power", "git"]

    if any(s in skill for s in soft):
        return "soft"
    if any(t in skill for t in tools):
        return "tool"
    return "technical"


def generate_steps(skill, skill_type, context):
    if skill_type == "soft":
        return [
            f"Understand how {skill} is used in a {context} role",
            f"Practice {skill} in real conversations or teamwork",
            f"Demonstrate {skill} in practical situations",
            f"Add examples showing impact of {skill} in your resume"
        ]

    if skill_type == "tool":
        return [
            f"Learn the main features of {skill}",
            f"Use {skill} on real {context} tasks",
            f"Create one output using {skill}",
            f"Mention results achieved using {skill}"
        ]

    return [
        f"Learn fundamentals of {skill} required for a {context} role",
        f"Practice {skill} through hands-on work",
        f"Apply {skill} in a real {context} project",
        f"Show measurable results using {skill}"
    ]


def analyze_profile(job_desc, resume_text, skills):
    resume_text = resume_text.lower()
    job_context = infer_job_context(job_desc)

    def skill_matches(skill, resume_text):
        return any(word in resume_text for word in skill.split())

    present = []
    missing = []

    for skill in skills:
        if skill_matches(skill, resume_text):
            present.append(skill)
        else:
            missing.append(skill)

    roadmap = {}
    for skill in missing:
        skill_type = infer_skill_type(skill)
        roadmap[skill] = generate_steps(skill, skill_type, job_context)

    # ✅ THIS RETURN FIXES EVERYTHING
    return present, missing, roadmap
