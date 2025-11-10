
import pandas as pd
import json

# Create detailed scoring rubric with specific evaluation criteria
detailed_scoring_rubric = {
    "Core Technical Proficiency (40 points)": {
        "Full-Stack Development (12 points)": {
            "10-12 points": "Expert in multiple frontend (React/Next.js/TypeScript) AND backend (Node.js/Python/Django) frameworks. Portfolio shows complex full-stack applications. 7+ years experience.",
            "7-9 points": "Strong proficiency in 2-3 frameworks. Has built complete applications. 5-7 years experience.",
            "4-6 points": "Competent in 1-2 frameworks. Some full-stack projects. 3-5 years experience.",
            "1-3 points": "Basic knowledge. Limited projects. <3 years or only frontend/backend.",
            "0 points": "No evidence of full-stack development"
        },
        "System Architecture & DevOps (10 points)": {
            "9-10 points": "Architected scalable systems. Deep experience with microservices, cloud infrastructure (AWS/GCP/Azure), CI/CD, containers. Led architecture decisions.",
            "6-8 points": "Strong DevOps skills. Implemented CI/CD pipelines. Experience with cloud and containerization.",
            "3-5 points": "Working knowledge of architecture concepts. Some cloud/DevOps experience.",
            "1-2 points": "Basic exposure to cloud or DevOps tools.",
            "0 points": "No architecture or DevOps experience"
        },
        "AI/ML Integration (10 points)": {
            "9-10 points": "Hands-on experience building AI products. LLM integration, ML model deployment, MLOps. Built GPT-based applications or similar.",
            "6-8 points": "Solid AI/ML integration experience. Used AI APIs in production. Understands ML workflows.",
            "3-5 points": "Some exposure to AI/ML. Basic integration work.",
            "1-2 points": "Theoretical knowledge or minimal exposure.",
            "0 points": "No AI/ML experience"
        },
        "Automation & RPA (5 points)": {
            "5 points": "Built multiple automation tools. Python scripts, workflow automation, internal tool development.",
            "3-4 points": "Created automation solutions. Some RPA or workflow tools.",
            "1-2 points": "Basic automation scripts.",
            "0 points": "No automation experience"
        },
        "Security & Scalability (3 points)": {
            "3 points": "Implemented security best practices. Scaled systems to handle high traffic. Performance optimization.",
            "2 points": "Aware of security and scalability. Some implementation.",
            "1 point": "Basic knowledge.",
            "0 points": "No evidence"
        }
    },
    "Product & Startup Execution (25 points)": {
        "End-to-End Product Delivery (10 points)": {
            "9-10 points": "Led multiple products from idea to production. Shipped MVPs that gained traction. 0-to-1 experience.",
            "6-8 points": "Delivered complete products. MVP experience. Hands-on in entire lifecycle.",
            "3-5 points": "Contributed to product development. Some end-to-end involvement.",
            "1-2 points": "Worked on product features only.",
            "0 points": "No product delivery experience"
        },
        "Pragmatic Decision Making (8 points)": {
            "7-8 points": "Made strategic tech decisions. Build vs buy. Balanced speed vs quality. Clear examples.",
            "5-6 points": "Involved in technical decisions. Understands trade-offs.",
            "3-4 points": "Some decision-making experience.",
            "1-2 points": "Followed others' decisions mostly.",
            "0 points": "No evidence of decision-making"
        },
        "Hands-on Coding (4 points)": {
            "4 points": "Active GitHub. Recent projects. Still codes regularly.",
            "3 points": "Recent coding work. GitHub or portfolio available.",
            "2 points": "Some coding, but less frequent.",
            "1 point": "Minimal recent coding.",
            "0 points": "No coding activity"
        },
        "Business-Tech Translation (3 points)": {
            "3 points": "Created tech roadmaps. Works closely with business stakeholders. Translates requirements effectively.",
            "2 points": "Some business-tech collaboration.",
            "1 point": "Limited experience.",
            "0 points": "No evidence"
        }
    },
    "Leadership & Cultural Fit (20 points)": {
        "Team Building & Mentorship (6 points)": {
            "6 points": "Built and managed engineering teams. Hired and mentored multiple developers. Strong leadership track record.",
            "4-5 points": "Led small teams. Mentored developers. Some hiring experience.",
            "2-3 points": "Informal mentorship. Tech lead experience.",
            "1 point": "Limited leadership.",
            "0 points": "No leadership experience"
        },
        "Entrepreneurial Ownership (8 points)": {
            "7-8 points": "Co-founder or founding team member. Started side projects/ventures. Clear ownership mindset.",
            "5-6 points": "Early startup employee. Side projects. Acts like owner.",
            "3-4 points": "Some entrepreneurial traits. Interest in startups.",
            "1-2 points": "Minimal entrepreneurial experience.",
            "0 points": "No startup or entrepreneurial experience"
        },
        "Grit & Adaptability (4 points)": {
            "4 points": "Thrived in chaotic environments. Pivot stories. Problem-solver. Startup experience.",
            "3 points": "Handled ambiguity well. Adaptable.",
            "2 points": "Some evidence of resilience.",
            "1 point": "Limited evidence.",
            "0 points": "Corporate-only background, no chaos tolerance"
        },
        "Collaboration (2 points)": {
            "2 points": "Strong cross-functional collaboration. Works well with product, ops, design.",
            "1 point": "Some collaboration.",
            "0 points": "Works in silo"
        }
    },
    "Domain Alignment (10 points)": {
        "Relevant Industry Experience (6 points)": {
            "6 points": "Direct experience in e-commerce, supply chain, SaaS, subscription models, or fintech.",
            "4-5 points": "Related industry experience.",
            "2-3 points": "Some tangential experience.",
            "1 point": "Minimal relevance.",
            "0 points": "No relevant industry experience"
        },
        "Domain Interest (4 points)": {
            "4 points": "Strong interest in sustainability, circular economy, IT automation, or B2B SME solutions. Evidence in resume.",
            "2-3 points": "Some interest indicated.",
            "1 point": "Minimal mention.",
            "0 points": "No domain interest"
        }
    },
    "Innovation Mindset (5 points)": {
        "Emerging Tech Experimentation (3 points)": {
            "3 points": "Experimented with LangChain, Vector DBs, GPT apps, new frameworks. Stays current.",
            "2 points": "Some experimentation with new tech.",
            "1 point": "Aware of emerging tech.",
            "0 points": "No evidence of innovation"
        },
        "Community & Thought Leadership (2 points)": {
            "2 points": "Active in hackathons, open source, blogs, GitHub, conference talks.",
            "1 point": "Some community involvement.",
            "0 points": "No community presence"
        }
    }
}

# Convert to readable format
rubric_text = json.dumps(detailed_scoring_rubric, indent=2)
print("Detailed Scoring Rubric Created")
print(f"Total Categories: {len(detailed_scoring_rubric)}")
