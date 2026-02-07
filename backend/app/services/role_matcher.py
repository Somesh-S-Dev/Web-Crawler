def match_job(job_title: str, job_description: str, job_location: str, skills: list, roles: list, locations: list) -> int:
    """
    Scores a job based on Title match, Skill match, and Location match.
    Threshold for keeping a job is score >= 4.
    """
    score = 0
    
    title_lower = job_title.lower()
    description_lower = job_description.lower() if job_description else ""
    location_lower = job_location.lower() if job_location else ""
    
    # 1. Title Match (+3)
    if any(role.lower() in title_lower for role in roles):
        score += 3
        
    # 2. Skill Match in Description (+2)
    # We check if at least one skill matches. More advanced matching could add points per skill.
    matched_skills = [skill for skill in skills if skill.lower() in description_lower]
    if matched_skills:
        score += 2
        
    # 3. Location Match (+1)
    if any(loc.lower() in location_lower or loc.lower() in description_lower for loc in locations):
        score += 1
        
    return score
