from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import uvicorn

app = FastAPI(title="PolicyNav - Quantum Policies")

# Templates & Static setup
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

# Sample dataset
quantum_policies = [
     {
     "scheme_name": "National Quantum Mission (NQM)",
            "agency": "Department of Science and Technology (DST)",
            "year": "2023",
            "category": "Quantum Computing & Communication",
            "benefits": "Research grants, infrastructure setup, startup incubation support.",
            "eligibility": "Academic institutions, startups, and R&D centers.",
            "objectives": "Scale up scientific and industrial R&D, build quantum computing labs, and create skilled manpower.",
            "funding": "₹6000 Crores (2023–2031)",
            "summary": "A major initiative by the Government of India to accelerate quantum research and innovation.",
            "impact": "Establishes four thematic hubs across India, boosting indigenous technology and global collaboration.",
            "similarity": "0.95"
        },
        {
            "scheme_name": "Quantum Communication Project (QCP)",
            "agency": "Centre for Development of Telematics (C-DOT)",
            "year": "2021",
            "category": "Quantum Communication",
            "benefits": "Development of secure quantum communication channels.",
            "eligibility": "Public and private telecom institutions.",
            "objectives": "Develop a nationwide quantum communication network ensuring data privacy.",
            "funding": "₹200 Crores",
            "summary": "Focuses on quantum key distribution (QKD) technology and secure data transfer.",
            "impact": "Enabled India's first end-to-end quantum encrypted communication link between Delhi and Mumbai.",
            "similarity": "0.89"
        },
        {
            "scheme_name": "Quantum Materials Research Initiative (QMRI)",
            "agency": "Indian Institute of Science (IISc)",
            "year": "2022",
            "category": "Quantum Materials",
            "benefits": "Funding for advanced material studies for qubits and superconductors.",
            "eligibility": "Universities, private R&D labs.",
            "objectives": "Discover and synthesize next-gen materials for quantum computing hardware.",
            "funding": "₹150 Crores",
            "summary": "Supports the development of superconducting qubits and topological materials.",
            "impact": "Improved quantum device stability and coherence times.",
            "similarity": "0.88"
        },
]
@app.get("/quantum", response_class=HTMLResponse)
async def quantum_search(request: Request, query: str = None):
    if not query:
        return templates.TemplateResponse("quantum.html", {"request": request})
    
    query_lower = query.lower()
    results = [p for p in quantum_policies if query_lower in p["scheme_name"].lower()]
    
    if not results:
        return templates.TemplateResponse("quantum.html", {"request": request, "error": "No matching quantum policy found."})
    
    return templates.TemplateResponse("quantum.html", {"request": request, "results": results, "query": query})

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return HTMLResponse("""
   <!DOCTYPE html>
<html>
<head>
  <title>PolicyNav</title>
  <style>
    body {
      margin: 0;
      padding: 0;
      font-family: 'Poppins', sans-serif;
      color: white;
      text-align: center;
      height: 100vh;
      background: url("OIP.jpg") no-repeat center center fixed;
      background-size: cover;
      position: relative;
      overflow: hidden;
    }

    /* ===== Overlay for readability ===== */
    body::before {
      content: "";
      position: absolute;
      top: 0; left: 0;
      width: 100%;
      height: 100%;
      background: rgba(0, 0, 0, 0.55);
      z-index: 0;
    }

    /* ===== Animated stars effect ===== */
    @keyframes twinkle {
      0%, 100% { opacity: 0.8; }
      50% { opacity: 1; }
    }

    .content {
      position: relative;
      z-index: 1;
      top: 50%;
      transform: translateY(-50%);
      background: rgba(0, 121, 107, 0.4);
      padding: 40px;
      border-radius: 20px;
      backdrop-filter: blur(10px);
      box-shadow: 0 0 20px rgba(255,255,255,0.2);
      animation: twinkle 3s infinite ease-in-out;
    }

    h1 {
      font-size: 2.5rem;
      margin-bottom: 10px;
      text-shadow: 0 0 15px rgba(255,255,255,0.4);
    }

    p {
      font-size: 1.2rem;
      margin-bottom: 25px;
    }

    a {
      padding: 12px 25px;
      background: linear-gradient(90deg, #00ACC1, #00796B);
      color: white;
      border-radius: 10px;
      text-decoration: none;
      font-weight: bold;
      transition: all 0.3s ease;
      box-shadow: 0 4px 10px rgba(0,0,0,0.3);
    }

    a:hover {
      background: linear-gradient(90deg, #004D40, #00ACC1);
      transform: scale(1.08);
      box-shadow: 0 0 15px rgba(0,255,200,0.5);
    }

    footer {
      position: absolute;
      bottom: 15px;
      width: 100%;
      color: #e0f7fa;
      font-size: 0.9rem;
      z-index: 1;
      text-shadow: 0 0 6px rgba(0,0,0,0.5);
    }
  </style>
</head>

<body>
  <div class="content">
    <h1>🏛️ Welcome to <span style="color:#80CBC4;">PolicyNav</span></h1>
    <p>Navigate and explore futuristic <b>Quantum-related</b> public policies guiding innovation in science and technology.</p>
    <a href="/quantum">⚛️ Explore Quantum Policies</a>
  </div>

  <footer>
    © 2025 PolicyNav | Powered by AI & Quantum Insights
  </footer>
</body>
</html>


    """)

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
