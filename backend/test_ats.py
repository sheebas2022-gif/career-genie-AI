from services.ats_score import calculate_ats_score

resume_skills = [
    "python",
    "react",
    "sql"
]

job_skills = [
    "python",
    "docker",
    "aws",
    "sql"
]

result = calculate_ats_score(
    resume_skills,
    job_skills
)

print(result)