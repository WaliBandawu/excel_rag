import pandas as pd
import os

def create_sample_excel():
    data_dir = "data"
    os.makedirs(data_dir, exist_ok=True)
    
    # Sheet 1: Project Overview
    df_overview = pd.DataFrame({
        "Topic": ["Project Alpha", "Project Beta", "Timeline", "Budget"],
        "Description": [
            "Project Alpha focuses on developing a new AI model for climate prediction.",
            "Project Beta is about optimizing supply chain logistics using quantum computing.",
            "Both projects are expected to complete by Q4 2025.",
            "The total budget for Alpha is $1.5M and for Beta is $2.0M."
        ]
    })

    # Sheet 2: Team Members
    df_team = pd.DataFrame({
        "Name": ["Alice", "Bob", "Charlie", "Diana"],
        "Role": ["Lead Scientist", "Data Engineer", "Project Manager", "Quantum Physicist"],
        "Project": ["Alpha", "Alpha", "Both", "Beta"],
        "Email": ["alice@example.com", "bob@example.com", "charlie@example.com", "diana@example.com"]
    })

    # Sheet 3: FAQs
    df_faq = pd.DataFrame({
        "Question": [
            "How do I access the Alpha dataset?",
            "What is the meeting schedule?",
            "Who approves budget requests?",
            "Where is the lab located?"
        ],
        "Answer": [
            "The Alpha dataset is stored on the secure server at /mnt/data/alpha.",
            "Weekly syncs are on Mondays at 10 AM EST.",
            "Charlie (Project Manager) approves all budget requests under $10k.",
            "The lab is in Building 4, Room 302."
        ]
    })

    file_path = os.path.join(data_dir, "project_data.xlsx")
    
    with pd.ExcelWriter(file_path) as writer:
        df_overview.to_excel(writer, sheet_name="Overview", index=False)
        df_team.to_excel(writer, sheet_name="Team", index=False)
        df_faq.to_excel(writer, sheet_name="FAQ", index=False)
        
    print(f"Sample Excel file created at {file_path}")

if __name__ == "__main__":
    create_sample_excel()
