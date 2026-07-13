def calculate_score(skills, projects, certifications):

    score = 50

    score += len(skills) * 3

    if projects.strip():
        score += 15

    if certifications.strip():
        score += 15

    return min(score, 100)