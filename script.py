
# Create a detailed scoring framework based on the JD requirements
# This will help structure the AI tool specification

scoring_framework = {
    "categories": [
        {
            "name": "Core Technical Proficiency",
            "weight": 40,
            "max_score": 40,
            "sub_criteria": [
                {
                    "criterion": "Full-Stack Development",
                    "max_points": 12,
                    "signals": [
                        "React, Next.js, TypeScript (Frontend)",
                        "Node.js, Python, Django (Backend)",
                        "Database management (SQL, NoSQL)"
                    ]
                },
                {
                    "criterion": "System Architecture & DevOps",
                    "max_points": 10,
                    "signals": [
                        "Microservices, REST/GraphQL APIs",
                        "Cloud infrastructure (AWS/Azure/GCP)",
                        "CI/CD pipelines",
                        "Docker/Kubernetes"
                    ]
                },
                {
                    "criterion": "AI/ML Integration",
                    "max_points": 10,
                    "signals": [
                        "LLMs (GPT APIs, ChatGPT integration)",
                        "ML model integration",
                        "NLP pipelines",
                        "MLOps experience"
                    ]
                },
                {
                    "criterion": "Automation & RPA",
                    "max_points": 5,
                    "signals": [
                        "Python automation scripts",
                        "Workflow automation tools",
                        "Internal tool development"
                    ]
                },
                {
                    "criterion": "Security & Scalability",
                    "max_points": 3,
                    "signals": [
                        "Authentication systems",
                        "Data protection practices",
                        "Performance optimization",
                        "Load balancing"
                    ]
                }
            ]
        },
        {
            "name": "Product & Startup Execution",
            "weight": 25,
            "max_score": 25,
            "sub_criteria": [
                {
                    "criterion": "End-to-End Product Delivery",
                    "max_points": 10,
                    "signals": [
                        "MVP to production experience",
                        "Prototype development",
                        "Launched products/platforms"
                    ]
                },
                {
                    "criterion": "Pragmatic Decision Making",
                    "max_points": 8,
                    "signals": [
                        "Build vs buy decisions",
                        "Agile/iterative approach",
                        "Tech stack selection"
                    ]
                },
                {
                    "criterion": "Hands-on Coding",
                    "max_points": 4,
                    "signals": [
                        "Active GitHub profile",
                        "Recent coding projects",
                        "Technical contributions"
                    ]
                },
                {
                    "criterion": "Business-Tech Translation",
                    "max_points": 3,
                    "signals": [
                        "Tech roadmap creation",
                        "Cross-functional collaboration",
                        "Stakeholder management"
                    ]
                }
            ]
        },
        {
            "name": "Leadership & Cultural Fit",
            "weight": 20,
            "max_score": 20,
            "sub_criteria": [
                {
                    "criterion": "Team Building & Mentorship",
                    "max_points": 6,
                    "signals": [
                        "Engineering team management",
                        "Hiring experience",
                        "Mentoring developers"
                    ]
                },
                {
                    "criterion": "Entrepreneurial Ownership",
                    "max_points": 8,
                    "signals": [
                        "Co-founder/founder experience",
                        "Side projects/startups",
                        "Ownership mentality indicators"
                    ]
                },
                {
                    "criterion": "Grit & Adaptability",
                    "max_points": 4,
                    "signals": [
                        "Startup experience",
                        "Pivot stories",
                        "Problem-solving in chaos"
                    ]
                },
                {
                    "criterion": "Collaboration",
                    "max_points": 2,
                    "signals": [
                        "Cross-team projects",
                        "Product/ops/design collaboration"
                    ]
                }
            ]
        },
        {
            "name": "Domain Alignment",
            "weight": 10,
            "max_score": 10,
            "sub_criteria": [
                {
                    "criterion": "Relevant Industry Experience",
                    "max_points": 6,
                    "signals": [
                        "E-commerce platforms",
                        "Supply chain systems",
                        "SaaS products",
                        "Subscription models",
                        "Fintech"
                    ]
                },
                {
                    "criterion": "Domain Interest",
                    "max_points": 4,
                    "signals": [
                        "Sustainability/circular economy interest",
                        "IT automation for SMEs",
                        "B2B solutions"
                    ]
                }
            ]
        },
        {
            "name": "Innovation Mindset",
            "weight": 5,
            "max_score": 5,
            "sub_criteria": [
                {
                    "criterion": "Emerging Tech Experimentation",
                    "max_points": 3,
                    "signals": [
                        "LangChain, Vector DBs",
                        "GPT-based applications",
                        "New frameworks/tools"
                    ]
                },
                {
                    "criterion": "Community & Thought Leadership",
                    "max_points": 2,
                    "signals": [
                        "Hackathon participation",
                        "Open source contributions",
                        "Technical blogs",
                        "GitHub activity",
                        "Conference talks"
                    ]
                }
            ]
        }
    ],
    "experience_requirements": {
        "minimum": "5+ years",
        "ideal": "7-10 years with startup experience",
        "bonus": "Previous CTO or founding team experience"
    },
    "location_preference": "India (Bangalore, Mumbai preferred), Remote OK",
    "contact_fields_to_extract": [
        "Name",
        "Email",
        "Phone Number",
        "Location/City",
        "Current Role/Designation",
        "Current Company",
        "Total Experience (Years)",
        "LinkedIn Profile",
        "GitHub Profile"
    ]
}

# Calculate total possible score
total_score = sum([cat["max_score"] for cat in scoring_framework["categories"]])
print(f"Total Maximum Score: {total_score}")
print("\nScoring Breakdown:")
for cat in scoring_framework["categories"]:
    print(f"- {cat['name']}: {cat['max_score']} points ({cat['weight']}%)")
