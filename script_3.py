
# Create comprehensive AI tool specification document with technical architecture

ai_tool_spec = """
# AI RESUME SCREENING TOOL - TECHNICAL SPECIFICATION
# For Revent CTO (Co-Founder Track) Position

## 1. SYSTEM OVERVIEW

### Purpose
Automated resume screening and scoring system to process 1000+ candidates for CTO role, 
extracting key information, scoring based on weighted criteria, and presenting ranked results 
in an interactive dashboard.

### Key Features
- Bulk resume upload (ZIP file support)
- Automated text extraction from multiple formats (PDF, DOCX, TXT)
- AI-powered scoring based on 5 weighted categories
- Contact information extraction
- Interactive ranking dashboard
- Export capabilities for shortlisted candidates

## 2. SYSTEM ARCHITECTURE

### Technology Stack Recommendations

#### Backend Processing:
- Python 3.9+ (Core language)
- FastAPI / Flask (API framework)
- Celery (Task queue for batch processing)
- Redis (Message broker)

#### NLP & AI Processing:
- spaCy (Named Entity Recognition for contact extraction)
- BERT / RoBERTa (Resume text classification)
- OpenAI GPT-4 API or Anthropic Claude API (Semantic understanding & scoring)
- Sentence-Transformers (Skill matching & similarity)
- LangChain (LLM orchestration)

#### Resume Parsing:
- PyMuPDF or pdfplumber (PDF extraction)
- python-docx (DOCX extraction)
- Tesseract OCR (Image-based PDFs)
- PyPDF2 (PDF processing)

#### Database:
- PostgreSQL (Structured candidate data)
- Elasticsearch (Full-text search)

#### Frontend Dashboard:
- React.js or Next.js
- Material-UI or Tailwind CSS
- Recharts or Chart.js (Data visualization)
- ag-Grid (Advanced table with sorting/filtering)

#### Cloud Infrastructure:
- AWS: S3 (storage), Lambda (processing), EC2 (hosting), RDS (database)
- Alternative: Google Cloud Platform or Azure

## 3. DATA FLOW

### Step 1: Resume Upload
- User uploads ZIP file containing resumes
- System extracts and validates file formats
- Files stored in cloud storage (S3)
- Batch processing job initiated

### Step 2: Text Extraction
- Parse PDFs using PyMuPDF/pdfplumber
- Extract text from DOCX using python-docx
- Apply OCR for scanned documents
- Clean and normalize text

### Step 3: Information Extraction
Using spaCy NER and custom patterns:
- Name (Person entity)
- Email (Regex pattern)
- Phone number (Regex with country code)
- Location (GPE entity)
- LinkedIn profile (URL pattern)
- GitHub profile (URL pattern)
- Current role (Custom NER training)
- Current company (Organization entity)
- Total experience (Calculated from dates)

### Step 4: AI Scoring Engine
For each resume, evaluate across 5 categories:

#### Category 1: Core Technical Proficiency (40 points)
Prompt template for LLM:
"Analyze this resume and score technical proficiency:
- Full-stack development skills (React, Node, Python, etc.): 0-12 points
- System architecture & DevOps (cloud, microservices, CI/CD): 0-10 points
- AI/ML integration experience: 0-10 points
- Automation & RPA: 0-5 points
- Security & scalability: 0-3 points

Resume text: {resume_text}

Provide detailed scoring with justification."

#### Category 2: Product & Startup Execution (25 points)
- End-to-end product delivery: 0-10 points
- Pragmatic decision making: 0-8 points
- Hands-on coding: 0-4 points
- Business-tech translation: 0-3 points

#### Category 3: Leadership & Cultural Fit (20 points)
- Team building & mentorship: 0-6 points
- Entrepreneurial ownership: 0-8 points
- Grit & adaptability: 0-4 points
- Collaboration: 0-2 points

#### Category 4: Domain Alignment (10 points)
- Relevant industry experience: 0-6 points
- Domain interest: 0-4 points

#### Category 5: Innovation Mindset (5 points)
- Emerging tech experimentation: 0-3 points
- Community & thought leadership: 0-2 points

### Step 5: Data Aggregation
- Store all extracted data and scores in PostgreSQL
- Index in Elasticsearch for search
- Calculate overall ranking (0-100 scale)

### Step 6: Dashboard Generation
- Display ranked candidates in table format
- Filters by score ranges, location, experience
- Search by skills, keywords
- Export shortlisted candidates to CSV/Excel

## 4. SCORING ALGORITHM

### Weighted Score Calculation:
Total Score = (Technical * 0.40) + (Product * 0.25) + (Leadership * 0.20) + 
              (Domain * 0.10) + (Innovation * 0.05)

### Experience Multiplier:
- 5-7 years: 1.0x
- 7-10 years: 1.1x
- 10+ years: 1.15x
- <5 years: 0.85x

### Bonus Points:
- Previous CTO/Co-founder: +5 points
- Active GitHub (100+ contributions): +3 points
- Bangalore/Mumbai location: +2 points

### Red Flags (Deductions):
- Frequent job changes (>3 in 2 years): -5 points
- No AI/ML experience: -5 points
- Corporate-only background (no startup): -3 points

## 5. DASHBOARD FEATURES

### Candidate Table Columns:
1. Rank (auto-calculated)
2. Name
3. Email
4. Phone
5. Location
6. Current Role
7. Current Company
8. Total Experience
9. LinkedIn URL
10. GitHub URL
11. Overall Score (0-100)
12. Technical Score
13. Product Score
14. Leadership Score
15. Domain Score
16. Innovation Score
17. Key Strengths (auto-generated summary)
18. Red Flags (auto-identified issues)
19. Status (Top Priority / High Priority / Consider / Not Shortlisted)

### Dashboard Functions:
- Sort by any column
- Filter by score ranges
- Search by keywords
- Multi-select candidates for bulk actions
- Export to CSV/Excel
- View detailed resume breakdown (modal)
- Mark candidates as "Contacted" / "Interview Scheduled" / "Rejected"
- Add manual notes

### Status Categorization:
- Top Priority: Score 80-100
- High Priority: Score 70-79
- Consider: Score 60-69
- Not Shortlisted: Score <60

## 6. IMPLEMENTATION PHASES

### Phase 1 (Week 1-2): Core Parsing
- Set up infrastructure
- Implement resume upload & text extraction
- Build contact information extraction

### Phase 2 (Week 3-4): AI Scoring
- Integrate LLM API
- Develop scoring prompts
- Test and calibrate scoring algorithm

### Phase 3 (Week 5-6): Dashboard Development
- Build React frontend
- Implement table with sorting/filtering
- Connect to backend API

### Phase 4 (Week 7-8): Testing & Refinement
- Test with sample resumes
- Refine scoring accuracy
- Optimize performance
- User acceptance testing

## 7. SAMPLE API ENDPOINTS

POST /api/upload-resumes
- Accepts ZIP file
- Returns job_id for tracking

GET /api/processing-status/{job_id}
- Returns processing progress

GET /api/candidates?limit=100&sort=score&filter=status:top
- Returns paginated candidate list

GET /api/candidate/{candidate_id}
- Returns detailed candidate profile

POST /api/export-candidates
- Body: list of candidate IDs
- Returns CSV/Excel file

PATCH /api/candidate/{candidate_id}/status
- Updates candidate status/notes

## 8. SAMPLE LLM PROMPT TEMPLATE

'''
You are an expert technical recruiter evaluating resumes for a CTO (Co-Founder Track) position 
at Revent, an early-stage AI-powered pre-owned electronics subscription startup.

ROLE REQUIREMENTS:
- 5+ years hands-on software development
- Full-stack expertise (React, Node, Python, etc.)
- System architecture & cloud infrastructure skills
- AI/ML integration experience
- Product delivery from MVP to production
- Entrepreneurial mindset and ownership
- Leadership potential

SCORING TASK:
Analyze the following resume and provide scores for each criterion. Use the detailed 
rubric provided below. Be objective and evidence-based.

RESUME TEXT:
{resume_text}

SCORING RUBRIC:
{detailed_rubric}

OUTPUT FORMAT (JSON):
{
  "technical_proficiency": {
    "full_stack": {"score": X, "justification": "..."},
    "architecture": {"score": X, "justification": "..."},
    "ai_ml": {"score": X, "justification": "..."},
    "automation": {"score": X, "justification": "..."},
    "security": {"score": X, "justification": "..."},
    "total": X
  },
  "product_execution": {
    "end_to_end": {"score": X, "justification": "..."},
    "decision_making": {"score": X, "justification": "..."},
    "hands_on_coding": {"score": X, "justification": "..."},
    "business_tech": {"score": X, "justification": "..."},
    "total": X
  },
  "leadership": {
    "team_building": {"score": X, "justification": "..."},
    "entrepreneurial": {"score": X, "justification": "..."},
    "grit": {"score": X, "justification": "..."},
    "collaboration": {"score": X, "justification": "..."},
    "total": X
  },
  "domain_alignment": {
    "industry_experience": {"score": X, "justification": "..."},
    "domain_interest": {"score": X, "justification": "..."},
    "total": X
  },
  "innovation": {
    "emerging_tech": {"score": X, "justification": "..."},
    "community": {"score": X, "justification": "..."},
    "total": X
  },
  "overall_score": X,
  "key_strengths": ["strength1", "strength2", "strength3"],
  "red_flags": ["flag1", "flag2"],
  "summary": "Brief 2-3 sentence summary of candidate fit"
}
'''

## 9. COST ESTIMATION

### One-time Development: $15,000 - $25,000
- Backend development: $6,000 - $10,000
- Frontend dashboard: $5,000 - $8,000
- AI integration & testing: $4,000 - $7,000

### Monthly Operating Costs (1000 resumes/month):
- Cloud hosting (AWS): $200 - $500
- LLM API calls (GPT-4): $300 - $800 (depending on volume)
- Database: $50 - $150
- Storage: $10 - $30
Total: ~$560 - $1,480/month

### Alternative: Use Open-Source Models
- Deploy Llama 3 or Mistral on GPU instance
- Reduces LLM costs significantly
- Higher infrastructure costs but lower per-request cost

## 10. SECURITY & COMPLIANCE

- GDPR compliance for candidate data
- Encryption at rest and in transit
- Role-based access control
- Audit logs for all actions
- Data retention policies
- Candidate consent management
- Resume data deletion after hiring cycle

## 11. SUCCESS METRICS

- Processing speed: <30 seconds per resume
- Extraction accuracy: >95% for contact fields
- Scoring consistency: <10% variance between similar profiles
- User satisfaction: >4/5 rating from hiring team
- Time saved: Reduce screening time by 80%
- Quality: Top 10% scores should yield 50%+ interview rate
"""

# Save specification to file
with open('ai_tool_specification.txt', 'w') as f:
    f.write(ai_tool_spec)

print("AI Tool Specification Document Created")
print(f"Document length: {len(ai_tool_spec)} characters")
print("\nKey sections covered:")
print("1. System Overview")
print("2. System Architecture")
print("3. Data Flow")
print("4. Scoring Algorithm")
print("5. Dashboard Features")
print("6. Implementation Phases")
print("7. API Endpoints")
print("8. LLM Prompt Template")
print("9. Cost Estimation")
print("10. Security & Compliance")
print("11. Success Metrics")
