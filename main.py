from pdf_reader import read_pdf
from llm import ask_llm


def main():

    resume_text = read_pdf("resume.pdf")

    job_description = """
Python Developer

Required Skills:

- Python
- SQL
- Git
- Docker
- AWS

Experience:

2+ Years

Knowledge of APIs and GitHub.
"""

    resume = ask_llm(resume_text, job_description)

    print("\n========== AI Resume Analyzer ==========\n")

    print("Name :", resume.name)
    print("Email :", resume.email)

    print("\nSkills")
    for skill in resume.skills:
        print("-", skill)

    print("\nProjects")
    for project in resume.projects:
        print("-", project)

    print("\nExperience")
    print(resume.experience)

    print("\nResume Match :", f"{resume.match_percentage}%")

    print("\nMissing Skills")
    for skill in resume.missing_skills:
        print("-", skill)

    print("\nRecommendation")
    print(resume.recommendation)


if __name__ == "__main__":
    main()