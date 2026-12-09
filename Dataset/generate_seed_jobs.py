# This script generates realistic local seed job postings from the resume categories.
import csv
from pathlib import Path

CATEGORIES = [
    ("ACCOUNTANT", "Accountant", ["Excel", "Accounting", "QuickBooks", "GAAP", "Finance"]),
    ("ADVOCATE", "Advocate", ["Legal Research", "Case Management", "Communication", "Documentation"]),
    ("AGRICULTURE", "Agriculture Specialist", ["Agriculture", "Crop Management", "Soil Testing", "Farming"]),
    ("APPAREL", "Apparel Designer", ["Fashion Design", "Adobe Illustrator", "Merchandising", "Textiles"]),
    ("ARTS", "Art Coordinator", ["Illustration", "Adobe Photoshop", "Creativity", "Portfolio Development"]),
    ("AUTOMOBILE", "Automotive Technician", ["Vehicle Maintenance", "Diagnostics", "Mechanical Repair", "Safety"]),
    ("AVIATION", "Aviation Operations Officer", ["Aviation", "Safety", "Flight Operations", "Documentation"]),
    ("BANKING", "Banking Officer", ["Banking", "Risk Management", "Customer Service", "Excel"]),
    ("BPO", "BPO Operations Executive", ["Communication", "CRM", "Data Entry", "Customer Service"]),
    ("BUSINESS-DEVELOPMENT", "Business Development Manager", ["Sales", "Negotiation", "CRM", "Strategy"]),
    ("CHEF", "Chef", ["Cooking", "Menu Planning", "Food Safety", "Teamwork"]),
    ("CONSTRUCTION", "Construction Engineer", ["Construction", "Project Management", "AutoCAD", "Safety"]),
    ("CONSULTANT", "Consultant", ["Business Analysis", "Strategy", "Communication", "Presentation"]),
    ("DESIGNER", "Designer", ["UI", "Figma", "Adobe XD", "Prototyping"]),
    ("DIGITAL-MEDIA", "Digital Media Specialist", ["SEO", "Social Media", "Google Analytics", "Content"]),
    ("ENGINEERING", "Engineer", ["Engineering", "Project Management", "MATLAB", "Problem Solving"]),
    ("FINANCE", "Financial Analyst", ["Finance", "Excel", "SQL", "Risk Management"]),
    ("FITNESS", "Fitness Trainer", ["Fitness", "Nutrition", "Customer Service", "Safety"]),
    ("HEALTHCARE", "Healthcare Assistant", ["Patient Care", "Medical Records", "Communication", "Healthcare"]),
    ("HR", "Human Resources Specialist", ["Recruitment", "Payroll", "Communication", "HR"]),
    ("INFORMATION-TECHNOLOGY", "Software Engineer", ["Python", "Java", "SQL", "Git", "React"]),
    ("PUBLIC-RELATIONS", "Public Relations Executive", ["Public Relations", "Media", "Communication", "Content"]),
    ("SALES", "Sales Representative", ["Sales", "CRM", "Negotiation", "Customer Service"]),
    ("TEACHER", "Teacher", ["Teaching", "Curriculum", "Communication", "Classroom Management"]),
]


def main():
    output = Path(__file__).resolve().parent / "seed_jobs.csv"
    rows = []
    for category, base_title, skills in CATEGORIES:
        levels = ["Junior", "Associate", "Senior", "Lead"]
        locations = ["Remote", "Mumbai", "Bangalore", "Delhi", "Chennai"]
        types = ["Full-time", "Contract", "Full-time", "Part-time"]
        for index in range(8):
            level = levels[index % len(levels)]
            title = f"{level} {base_title}"
            extra = f" Collaborate with stakeholders, meet service targets, and maintain professional documentation."
            description = (
                f"We are hiring a {level.lower()} {base_title.lower()} for a growing organization. "
                f"Responsibilities include planning, execution, reporting, and cross-team collaboration. "
                f"{extra}"
            )
            rows.append({
                "title": title,
                "description": description,
                "required skills": "|".join(skills),
                "category": category,
                "location": locations[index % len(locations)],
                "type": types[index % len(types)],
            })
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["title", "description", "required skills", "category", "location", "type"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Created {len(rows)} seed jobs: {output}")


if __name__ == "__main__":
    main()
