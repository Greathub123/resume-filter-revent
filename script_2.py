
# Create sample dashboard data structure showing what the output should look like
import pandas as pd

# Sample candidate data structure for the dashboard
sample_candidates = [
    {
        "Rank": 1,
        "Name": "Amit Kumar",
        "Email": "amit.kumar@example.com",
        "Phone": "+91-9876543210",
        "Location": "Bangalore, Karnataka",
        "Current Role": "Senior Engineering Manager",
        "Current Company": "TechCorp India",
        "Total Experience": "8 years",
        "LinkedIn": "linkedin.com/in/amitkumar",
        "GitHub": "github.com/amitkumar",
        "Overall Score": 87,
        "Technical Score": 36,
        "Product Score": 22,
        "Leadership Score": 17,
        "Domain Score": 8,
        "Innovation Score": 4,
        "Key Strengths": "Full-stack expert, Built AI-powered products, Startup experience",
        "Red Flags": "None identified",
        "Status": "Top Priority"
    },
    {
        "Rank": 2,
        "Name": "Priya Sharma",
        "Email": "priya.s@example.com",
        "Phone": "+91-9123456789",
        "Location": "Mumbai, Maharashtra",
        "Current Role": "Tech Lead",
        "Current Company": "E-commerce Startup",
        "Total Experience": "7 years",
        "LinkedIn": "linkedin.com/in/priyasharma",
        "GitHub": "github.com/priyash",
        "Overall Score": 82,
        "Technical Score": 34,
        "Product Score": 21,
        "Leadership Score": 15,
        "Domain Score": 8,
        "Innovation Score": 4,
        "Key Strengths": "E-commerce platform experience, AI integration, Leadership",
        "Red Flags": "Limited DevOps experience",
        "Status": "High Priority"
    },
    {
        "Rank": 3,
        "Name": "Rahul Verma",
        "Email": "rahul.verma@example.com",
        "Phone": "+91-9988776655",
        "Location": "Pune, Maharashtra",
        "Current Role": "Solutions Architect",
        "Current Company": "Cloud Services Inc",
        "Total Experience": "9 years",
        "LinkedIn": "linkedin.com/in/rahulverma",
        "GitHub": "github.com/rahulv",
        "Overall Score": 79,
        "Technical Score": 35,
        "Product Score": 19,
        "Leadership Score": 14,
        "Domain Score": 7,
        "Innovation Score": 4,
        "Key Strengths": "Cloud architecture expert, Scalability focus, Strong technical",
        "Red Flags": "Limited startup experience, No co-founder background",
        "Status": "High Priority"
    },
    {
        "Rank": 4,
        "Name": "Sneha Patel",
        "Email": "sneha.patel@example.com",
        "Phone": "+91-9876512345",
        "Location": "Bangalore, Karnataka",
        "Current Role": "Co-Founder & CTO",
        "Current Company": "GreenTech Solutions",
        "Total Experience": "6 years",
        "LinkedIn": "linkedin.com/in/snehapatel",
        "GitHub": "github.com/snehap",
        "Overall Score": 76,
        "Technical Score": 30,
        "Product Score": 20,
        "Leadership Score": 18,
        "Domain Score": 6,
        "Innovation Score": 2,
        "Key Strengths": "Co-founder experience, Ownership mindset, Product delivery",
        "Red Flags": "Below 7 years experience, Limited AI/ML background",
        "Status": "Consider"
    },
    {
        "Rank": 5,
        "Name": "Vikram Singh",
        "Email": "vikram.singh@example.com",
        "Phone": "+91-9123450987",
        "Location": "Delhi NCR",
        "Current Role": "Engineering Manager",
        "Current Company": "Enterprise Corp",
        "Total Experience": "10 years",
        "LinkedIn": "linkedin.com/in/vikramsingh",
        "GitHub": "Not Available",
        "Overall Score": 68,
        "Technical Score": 28,
        "Product Score": 17,
        "Leadership Score": 16,
        "Domain Score": 5,
        "Innovation Score": 2,
        "Key Strengths": "Strong leadership, Team management, Long experience",
        "Red Flags": "Corporate background only, No GitHub, Limited startup exposure",
        "Status": "Consider"
    },
    {
        "Rank": 50,
        "Name": "Ankit Joshi",
        "Email": "ankit.j@example.com",
        "Phone": "+91-9765432100",
        "Location": "Hyderabad, Telangana",
        "Current Role": "Software Engineer",
        "Current Company": "Software Services Ltd",
        "Total Experience": "4 years",
        "LinkedIn": "linkedin.com/in/ankitjoshi",
        "GitHub": "github.com/ankitj",
        "Overall Score": 42,
        "Technical Score": 18,
        "Product Score": 10,
        "Leadership Score": 8,
        "Domain Score": 4,
        "Innovation Score": 2,
        "Key Strengths": "Good technical skills, Active coder",
        "Red Flags": "Below experience threshold, No leadership, No startup exposure",
        "Status": "Not Shortlisted"
    }
]

# Create DataFrame
dashboard_df = pd.DataFrame(sample_candidates)

# Save to CSV
dashboard_df.to_csv('sample_candidate_dashboard.csv', index=False)

print("Sample Dashboard Data Created")
print(f"\nTotal Candidates: {len(dashboard_df)}")
print(f"\nTop 3 Candidates:")
print(dashboard_df[['Rank', 'Name', 'Overall Score', 'Status']].head(3).to_string(index=False))
print(f"\n\nDashboard Columns: {', '.join(dashboard_df.columns.tolist())}")
