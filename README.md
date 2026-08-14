
# 🎯 RoleFit AI

### AI-Powered Job-Specific Resume Customization

> **Make your resume more relevant to the job — without making up anything about the candidate.**

RoleFit AI is an AI-powered resume customization system that analyzes a candidate's resume and a target Job Description (JD), identifies genuinely relevant skills and experience, and generates a job-specific resume.

The key focus of RoleFit AI is **factual accuracy**.

Unlike a simple LLM-based resume generator, RoleFit AI separates **information extraction, job matching, and resume generation** so that the Job Description can influence what is emphasized, but cannot create candidate experience that does not exist.

---

## 🚀 Live Demo

🌐 **Try RoleFit AI:**  
https://rolefit-ai.streamlit.app/

---

## 📌 Problem Statement

Job seekers often use the same generic resume for multiple job applications.

Manually customizing a resume for every job is:

- ⏳ Time-consuming
- 🔄 Repetitive
- 🎯 Difficult to optimize for different roles
- ⚠️ Prone to missing relevant experience

Using an LLM directly for resume customization introduces another problem:

> **The model may invent skills, technologies, responsibilities, projects, or achievements that the candidate never had.**

### The goal of RoleFit AI

Build a system that answers:

> **"Which existing candidate evidence is most relevant to this particular job?"**

and then uses that evidence to create a customized resume.

### Core Principle

```text
JD relevance without fabrication.

The Job Description determines relevance.

The original resume determines truth.

✨ Key Features
📄 Resume Analysis

Extracts the candidate's resume into a structured ResumeProfile.

The analyzer extracts:

Contact information
Summary
Skills
Experience
Projects
Education
Certifications
Achievements
Dates and metrics
🧠 Job Description Analysis

Converts the Job Description into a structured JDProfile.

It identifies:

Job title
Required skills
Preferred skills
Responsibilities
Qualifications
Important keywords
Domain requirements
🔍 Resume–JD Matching

Compares the candidate's existing information with the Job Description.

The matcher identifies:

Relevant skills
Missing skills
Relevant experience
Relevant projects
Overall job relevance
✍️ AI Resume Customization

The customization model:

Rewrites existing experience professionally
Prioritizes relevant projects
Prioritizes relevant skills
Uses JD terminology when supported by candidate evidence
Improves relevance and readability

It is explicitly instructed not to fabricate candidate information.

🛡️ Structured Output Validation

LLM output is validated using Pydantic schemas.

This prevents malformed structured data from silently moving through the pipeline.

LLM Response
     ↓
Pydantic Parser
     ↓
Schema Validation
     ↓
Valid CustomizedResume
📑 PDF Generation

The final customized resume is rendered into a downloadable PDF using ReportLab.

🖥️ Streamlit Interface

RoleFit AI provides a simple web interface where users can:

Upload their resume
Provide a Job Description
Run the AI pipeline
Review the customized resume
Generate/download the final PDF
🏗️ System Architecture
                         ┌───────────────────┐
                         │    Resume PDF     │
                         └─────────┬─────────┘
                                   │
                                   ▼
                     ┌─────────────────────────┐
                     │    Resume Analyzer      │
                     │ Qwen2.5-7B-Instruct     │
                     └────────────┬────────────┘
                                  │
                           ResumeProfile
                                  │
                                  ▼
                    ┌──────────────────────────┐
                    │        LangGraph         │
                    │       Orchestration      │
                    └────────────┬─────────────┘
                                 │
                                 │
        ┌────────────────────────┴─────────────────────┐
        │                                              │
        ▼                                              ▲
┌─────────────────────┐                      ┌─────────────────────┐
│    JD Analyzer      │                      │  Job Description    │
│ Qwen2.5-7B-Instruct │◄─────────────────────│        Input        │
└──────────┬──────────┘                      └─────────────────────┘
           │
      JDProfile
           │
           ▼
┌──────────────────────────┐
│        Matcher           │
│      Python Logic        │
└────────────┬─────────────┘
             │
        MatchResult
             │
             ▼
┌──────────────────────────┐
│   Resume Customizer      │
│    openai/gpt-oss-20b    │
└────────────┬─────────────┘
             │
      CustomizedResume
             │
             ▼
┌──────────────────────────┐
│   Pydantic Validation    │
└────────────┬─────────────┘
             │
             ▼
┌──────────────────────────┐
│      ReportLab PDF       │
└────────────┬─────────────┘
             │
             ▼
      ┌───────────────┐
      │ Final Resume  │
      └───────────────┘
🤖 Model Architecture

RoleFit AI uses different models for different tasks.

Component	Model / Technology	Purpose
Resume Analyzer	Qwen/Qwen2.5-7B-Instruct	Resume information extraction
JD Analyzer	Qwen/Qwen2.5-7B-Instruct	Job requirement extraction
Matcher	Python	Resume–JD relevance calculation
Customizer	openai/gpt-oss-20b	Resume rewriting and customization
Validation	Pydantic	Structured output validation
Workflow	LangGraph	Pipeline orchestration
PDF	ReportLab	Resume PDF generation
UI	Streamlit	Web interface
Why use separate models?

The analysis stage is primarily an information extraction problem.

The customization stage is a more complex generation and rewriting problem.

Therefore:

Extraction
    ↓
Qwen2.5-7B-Instruct

        +

Customization
    ↓
GPT-OSS 20B

This modular architecture also makes it easier to replace or upgrade individual models without redesigning the entire application.

🔐 Factual Accuracy Architecture

One of the main design goals of RoleFit AI is preventing resume hallucination.

The system follows four rules:

┌───────────────────────────────────────────┐
│              SOURCE OF TRUTH              │
│                                           │
│ Resume = Candidate Facts                  │
│ JD = Relevance Information                │
│ MatchResult = Prioritization              │
│ Customizer = Controlled Rewriting         │
│                                           │
└───────────────────────────────────────────┘
The customizer is NOT allowed to:

❌ Invent skills
❌ Invent technologies
❌ Invent projects
❌ Invent employment
❌ Invent responsibilities
❌ Invent metrics
❌ Invent certifications
❌ Claim JD requirements as candidate experience

Instead, it can:

✅ Reorder existing information
✅ Highlight relevant skills
✅ Prioritize relevant projects
✅ Rewrite existing descriptions
✅ Use JD terminology when candidate evidence supports it

🧩 LangGraph Workflow

The complete application is organized as a graph.

START
  │
  ▼
Analyze Resume
  │
  ▼
Analyze JD
  │
  ▼
Match Resume ↔ JD
  │
  ▼
Customize Resume
  │
  ▼
Generate PDF
  │
  ▼
END

This makes each stage independently testable and easier to debug.

📂 Project Structure
RoleFit-AI/
│
├── app.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── customizer.py
│   ├── graph.py
│   ├── jd_analyzer.py
│   ├── llm_client.py
│   ├── matcher.py
│   ├── parser.py
│   ├── pdf_renderer.py
│   ├── resume_analyzer.py
│   └── schemas.py
│
└── tests/
    ├── test_graph.py
    ├── test_jd_analyzer.py
    ├── test_llm.py
    ├── test_matcher.py
    ├── test_pdf.py
    └── test_resume_analyzer.py
🛠️ Tech Stack
Programming
Python
AI / LLM
Hugging Face
Qwen2.5-7B-Instruct
GPT-OSS 20B
AI Frameworks
LangChain
LangGraph
Validation
Pydantic
Frontend
Streamlit
PDF
ReportLab
Environment
Python virtual environment
.env for API configuration
Git / GitHub
⚙️ Installation
1. Clone the repository
git clone https://github.com/rajhansbagri09/RoleFit-AI.git
cd RoleFit-AI

Replace the repository URL above if your final GitHub repository uses a different name.

2. Create a virtual environment
Windows
python -m venv venv

Activate it:

venv\Scripts\activate
3. Install dependencies
pip install -r requirements.txt
4. Configure environment variables

Create a .env file:

HF_TOKEN=your_huggingface_token
Important

Never commit your .env file to GitHub.

Your .gitignore should contain:

.env
__pycache__/
*.pyc
▶️ Run the Application

Start Streamlit:

streamlit run app.py

The application will open in your browser.

🧪 Testing

Individual components can be tested independently.

Test LLM
python -m tests.test_llm
Test Resume Analyzer
python -m tests.test_resume_analyzer
Test JD Analyzer
python -m tests.test_jd_analyzer
Test Matcher
python -m tests.test_matcher
Test PDF Renderer
python -m tests.test_pdf
Test Complete Graph
python -m tests.test_graph
🔄 Example Workflow
Input
Resume:
Python, Machine Learning, OpenCV, TensorFlow,
Computer Vision projects...

JD:
Looking for an ML Intern with experience in
Python, PyTorch, CNNs and Computer Vision.
RoleFit AI identifies
Relevant:
✓ Python
✓ Machine Learning
✓ Computer Vision
✓ OpenCV
✓ Deep Learning evidence

Not supported:
✗ PyTorch experience
✗ Medical imaging experience
✗ Ultrasound experience
✗ DICOM experience

The system should not claim that the candidate has PyTorch, ultrasound, DICOM, or medical imaging experience simply because those appear in the JD.

🚧 Challenges Faced
1. LLM Hallucination

Initially, the customization model sometimes added JD-specific technologies or responsibilities that were not present in the candidate's resume.

Solution

Introduced strict source-of-truth rules and separated:

Extraction
    ↓
Matching
    ↓
Customization
2. Invalid Structured Output

LLMs sometimes returned:

Markdown
Explanations
Invalid JSON
Missing fields
null values where strings were expected
Solution

Implemented:

Pydantic Schema
      ↓
PydanticOutputParser
      ↓
Validation

Invalid output is rejected instead of being passed forward.

3. Model Provider Issues

Different models were tested during development.

Some models were unavailable through the configured Hugging Face inference provider, while others produced inconsistent structured output.

This led to the final modular model architecture where analysis and customization use separate model configurations.

4. PDF Rendering

Some Unicode characters such as special dash characters caused rendering issues in generated PDFs.

Solution

Unsupported Unicode characters are normalized before PDF generation.

📈 Future Improvements
🔎 1. Factual Consistency Checker

Add a final verification agent that compares:

Original Resume
       ↓
Customized Resume
       ↓
Claim Verification

and flags unsupported claims.

🎯 2. Better ATS Optimization

Improve keyword relevance while maintaining the anti-fabrication constraint.

👤 3. Human-in-the-Loop

Allow users to review and edit the customized resume before generating the final PDF.

🎨 4. Multiple Resume Templates

Add professional resume templates based on:

Software Engineering
AI/ML
Data Science
HR
Business
Marketing
📊 5. Evaluation Framework

Create a benchmark dataset containing multiple resumes and JDs.

Evaluate:

Resume relevance
Factual consistency
Keyword coverage
Hallucination rate
Output quality

🔎 6. LLM Observability

RoleFit AI uses **LangSmith** to trace and debug the LangChain/LangGraph workflow.

It helps with:

- Tracking LLM calls
- Inspecting prompts and responses
- Debugging LangGraph execution
- Monitoring individual pipeline steps
- Identifying model/output issues during development

The workflow can be inspected as:

Resume Analyzer
      ↓
JD Analyzer
      ↓
Matcher
      ↓
Customizer
      ↓
PDF Generator
☁️ 7. Production Architecture

Future production version could include:

Streamlit / Web Frontend
          ↓
      FastAPI
          ↓
      LangGraph
          ↓
   LLM Inference Layer
          ↓
      Database
          ↓
      Monitoring
🎯 What Makes RoleFit AI Different?

Most resume generators focus on:

JD → Generate Resume

RoleFit AI focuses on:

Resume
   ↓
Extract Candidate Facts
   ↓
JD
   ↓
Determine Relevance
   ↓
Prioritize Existing Evidence
   ↓
Rewrite Carefully
   ↓
Validate
   ↓
Generate Resume

The objective is not to make the candidate appear more qualified.

The objective is to make their existing qualifications easier to discover and more relevant to the target role.

👨‍💻 Author
Rajhans Bagri

B.Tech CSE — Artificial Intelligence
Gautam Buddha University

📧 rajhansbagri09@gmail.com

🔗 LinkedIn:
https://www.linkedin.com/in/rajhansbagri09

💻 GitHub:
https://github.com/rajhansbagri09

🌐 Portfolio:
https://resumeportfolio.in/rajhans09

⭐ Project

If you find RoleFit AI useful, consider giving the repository a ⭐ on GitHub.

RoleFit AI — Tailor the resume. Preserve the truth.


### One important thing before you paste it

I intentionally **didn't claim features you haven't actually implemented** as current features. For example, the factual consistency checker, ATS optimizer, authentication, database, and monitoring are clearly marked as **future upgrades**.

Also, your README currently says:

> `git clone https://github.com/rajhansbagri09/RoleFit-AI.git`

**Don't use that URL unless your actual repository has that exact name.** If you give me your 