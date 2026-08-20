<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>DSA AI Coach - Interactive Architecture & Documentation</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;600&family=Plus+Jakarta+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">
  
  <style>
    :root {
      --bg-dark: #090d16;
      --bg-card: rgba(18, 26, 43, 0.75);
      --bg-card-hover: rgba(26, 38, 64, 0.9);
      --primary-cyan: #00f2fe;
      --primary-blue: #4facfe;
      --accent-purple: #9d4edd;
      --accent-pink: #f72585;
      --accent-green: #06d6a0;
      --accent-amber: #ffd166;
      --text-main: #e2e8f0;
      --text-muted: #94a3b8;
      --border-glow: rgba(0, 242, 254, 0.25);
      --code-bg: #0d1321;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      scroll-behavior: smooth;
    }

    body {
      background-color: var(--bg-dark);
      color: var(--text-main);
      font-family: 'Plus Jakarta Sans', sans-serif;
      line-height: 1.6;
      overflow-x: hidden;
      background-image: 
        radial-gradient(circle at 10% 20%, rgba(79, 172, 254, 0.08) 0%, transparent 40%),
        radial-gradient(circle at 90% 80%, rgba(157, 78, 221, 0.08) 0%, transparent 40%);
    }

    /* Animated Glowing Header */
    .hero {
      position: relative;
      padding: 5rem 2rem 4rem;
      text-align: center;
      background: linear-gradient(180deg, rgba(13, 19, 33, 0.9) 0%, transparent 100%);
      border-bottom: 1px solid rgba(255, 255, 255, 0.05);
      overflow: hidden;
    }

    .hero::before {
      content: '';
      position: absolute;
      top: -50%;
      left: 50%;
      transform: translateX(-50%);
      width: 600px;
      height: 300px;
      background: linear-gradient(90deg, var(--primary-cyan), var(--accent-purple));
      filter: blur(140px);
      opacity: 0.25;
      z-index: 0;
      animation: pulseGlow 8s infinite alternate;
    }

    @keyframes pulseGlow {
      0% { opacity: 0.15; transform: translateX(-50%) scale(0.9); }
      100% { opacity: 0.35; transform: translateX(-50%) scale(1.1); }
    }

    .hero-content {
      position: relative;
      z-index: 1;
      max-width: 900px;
      margin: 0 auto;
    }

    .badge {
      display: inline-block;
      padding: 0.4rem 1.2rem;
      font-size: 0.8rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 1.5px;
      border-radius: 999px;
      background: rgba(0, 242, 254, 0.1);
      color: var(--primary-cyan);
      border: 1px solid rgba(0, 242, 254, 0.3);
      margin-bottom: 1.5rem;
      box-shadow: 0 0 15px rgba(0, 242, 254, 0.2);
    }

    .hero h1 {
      font-size: 3.5rem;
      font-weight: 800;
      letter-spacing: -1px;
      background: linear-gradient(135deg, #ffffff 0%, var(--primary-cyan) 50%, var(--accent-purple) 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      margin-bottom: 1.2rem;
      animation: titleShimmer 6s infinite linear;
    }

    .hero p {
      font-size: 1.2rem;
      color: var(--text-muted);
      max-width: 750px;
      margin: 0 auto 2rem;
    }

    /* Navigation / Quick Links */
    .nav-bar {
      display: flex;
      justify-content: center;
      gap: 1rem;
      flex-wrap: wrap;
      margin-top: 1rem;
    }

    .nav-link {
      padding: 0.6rem 1.2rem;
      border-radius: 8px;
      background: rgba(255, 255, 255, 0.03);
      color: var(--text-muted);
      text-decoration: none;
      font-size: 0.9rem;
      font-weight: 600;
      border: 1px solid rgba(255, 255, 255, 0.08);
      transition: all 0.3s ease;
    }

    .nav-link:hover {
      color: var(--primary-cyan);
      border-color: var(--primary-cyan);
      background: rgba(0, 242, 254, 0.05);
      transform: translateY(-2px);
      box-shadow: 0 4px 12px rgba(0, 242, 254, 0.15);
    }

    /* Layout Containers */
    .container {
      max-width: 1200px;
      margin: 0 auto;
      padding: 3rem 1.5rem;
    }

    .section-title {
      font-size: 2rem;
      font-weight: 700;
      color: #fff;
      margin-bottom: 0.5rem;
      display: flex;
      align-items: center;
      gap: 0.8rem;
    }

    .section-title::before {
      content: '';
      width: 5px;
      height: 1.8rem;
      background: linear-gradient(180deg, var(--primary-cyan), var(--accent-purple));
      border-radius: 4px;
    }

    .section-desc {
      color: var(--text-muted);
      margin-bottom: 2rem;
    }

    /* Grid Layouts */
    .grid-2 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
      gap: 1.5rem;
      margin-bottom: 3rem;
    }

    .grid-3 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      gap: 1.5rem;
      margin-bottom: 3rem;
    }

    .grid-5 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
      gap: 1.2rem;
      margin-bottom: 3rem;
    }

    /* Cards */
    .card {
      background: var(--bg-card);
      border: 1px solid rgba(255, 255, 255, 0.06);
      border-radius: 14px;
      padding: 1.8rem;
      backdrop-filter: blur(12px);
      transition: all 0.35s cubic-bezier(0.16, 1, 0.3, 1);
      position: relative;
      overflow: hidden;
    }

    .card::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: radial-gradient(circle at top right, rgba(0, 242, 254, 0.08), transparent 60%);
      pointer-events: none;
    }

    .card:hover {
      transform: translateY(-5px);
      border-color: rgba(0, 242, 254, 0.4);
      background: var(--bg-card-hover);
      box-shadow: 0 12px 30px -10px rgba(0, 242, 254, 0.2);
    }

    .card h3 {
      color: #fff;
      font-size: 1.25rem;
      margin-bottom: 0.8rem;
      font-weight: 700;
    }

    .card p, .card li {
      color: var(--text-muted);
      font-size: 0.95rem;
    }

    .card ul {
      list-style: none;
      margin-top: 0.8rem;
    }

    .card ul li {
      position: relative;
      padding-left: 1.2rem;
      margin-bottom: 0.4rem;
    }

    .card ul li::before {
      content: '▹';
      position: absolute;
      left: 0;
      color: var(--primary-cyan);
    }

    /* Animated Interactive Pipeline / Flowchart */
    .pipeline-container {
      background: var(--code-bg);
      border: 1px solid rgba(0, 242, 254, 0.2);
      border-radius: 16px;
      padding: 2.5rem;
      margin-bottom: 3rem;
      box-shadow: inset 0 0 40px rgba(0, 0, 0, 0.5);
    }

    .interactive-nodes {
      display: flex;
      flex-direction: column;
      gap: 1.5rem;
      align-items: center;
      position: relative;
    }

    .flow-row {
      display: flex;
      justify-content: center;
      gap: 1.5rem;
      width: 100%;
      flex-wrap: wrap;
    }

    .node {
      background: rgba(26, 38, 64, 0.85);
      border: 1px solid rgba(255, 255, 255, 0.1);
      border-radius: 12px;
      padding: 1.2rem 1.8rem;
      text-align: center;
      min-width: 180px;
      cursor: pointer;
      position: relative;
      transition: all 0.3s ease;
      box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    }

    .node:hover, .node.active {
      border-color: var(--primary-cyan);
      box-shadow: 0 0 25px rgba(0, 242, 254, 0.4);
      transform: scale(1.05);
      background: rgba(30, 48, 85, 0.95);
    }

    .node-title {
      font-weight: 700;
      color: #fff;
      font-size: 1rem;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 0.5rem;
    }

    .node-subtitle {
      font-size: 0.75rem;
      color: var(--primary-cyan);
      text-transform: uppercase;
      letter-spacing: 1px;
      margin-top: 0.3rem;
    }

    .node-arrow {
      color: var(--primary-cyan);
      font-size: 1.5rem;
      display: flex;
      align-items: center;
      justify-content: center;
      animation: bounce 2s infinite ease-in-out;
    }

    @keyframes bounce {
      0%, 100% { transform: translateY(0); }
      50% { transform: translateY(5px); }
    }

    .dynamic-output-box {
      margin-top: 2rem;
      background: rgba(13, 19, 33, 0.95);
      border-left: 4px solid var(--primary-cyan);
      border-radius: 8px;
      padding: 1.2rem;
      font-family: 'Fira Code', monospace;
      font-size: 0.9rem;
      color: #a5b4fc;
      min-height: 80px;
      transition: all 0.3s ease;
    }

    /* Terminal & Code Blocks */
    .terminal {
      background: var(--code-bg);
      border-radius: 12px;
      border: 1px solid rgba(255, 255, 255, 0.1);
      overflow: hidden;
      margin-bottom: 2rem;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
    }

    .terminal-header {
      background: rgba(255, 255, 255, 0.03);
      padding: 0.8rem 1.2rem;
      display: flex;
      align-items: center;
      gap: 0.5rem;
      border-bottom: 1px solid rgba(255, 255, 255, 0.05);
    }

    .dot {
      width: 12px;
      height: 12px;
      border-radius: 50%;
    }
    .dot-red { background: #ff5f56; }
    .dot-yellow { background: #ffbd2e; }
    .dot-green { background: #27c93f; }

    .terminal-title {
      font-family: 'Fira Code', monospace;
      font-size: 0.8rem;
      color: var(--text-muted);
      margin-left: auto;
    }

    pre {
      padding: 1.2rem;
      font-family: 'Fira Code', monospace;
      font-size: 0.85rem;
      line-height: 1.6;
      color: #cbd5e1;
      overflow-x: auto;
    }

    .token-keyword { color: var(--accent-purple); font-weight: 600; }
    .token-fn { color: var(--primary-cyan); }
    .token-str { color: var(--accent-green); }
    .token-comment { color: #64748b; font-style: italic; }
    .token-accent { color: var(--accent-pink); }

    /* Interactive Simulation Tabs */
    .tab-container {
      display: flex;
      gap: 0.5rem;
      margin-bottom: 1rem;
      overflow-x: auto;
    }

    .tab-btn {
      padding: 0.6rem 1.2rem;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid rgba(255, 255, 255, 0.1);
      border-radius: 8px;
      color: var(--text-muted);
      cursor: pointer;
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-weight: 600;
      transition: all 0.3s ease;
    }

    .tab-btn.active, .tab-btn:hover {
      background: var(--primary-blue);
      color: #fff;
      border-color: var(--primary-blue);
      box-shadow: 0 0 15px rgba(79, 172, 254, 0.3);
    }

    .tab-content {
      display: none;
    }
    .tab-content.active {
      display: block;
      animation: fadeIn 0.4s ease;
    }

    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(8px); }
      to { opacity: 1; transform: translateY(0); }
    }

    /* Badges & Tags */
    .tag {
      display: inline-block;
      padding: 0.25rem 0.6rem;
      font-size: 0.75rem;
      font-weight: 600;
      border-radius: 6px;
      margin: 0.2rem;
    }
    .tag-cyan { background: rgba(0, 242, 254, 0.15); color: var(--primary-cyan); }
    .tag-purple { background: rgba(157, 78, 221, 0.15); color: var(--accent-purple); }
    .tag-green { background: rgba(6, 214, 160, 0.15); color: var(--accent-green); }
    .tag-amber { background: rgba(255, 209, 102, 0.15); color: var(--accent-amber); }

    /* Footer */
    footer {
      text-align: center;
      padding: 4rem 2rem;
      border-top: 1px solid rgba(255, 255, 255, 0.05);
      color: var(--text-muted);
      font-size: 0.9rem;
      background: rgba(13, 19, 33, 0.8);
    }

    /* Responsive */
    @media (max-width: 768px) {
      .hero h1 { font-size: 2.3rem; }
      .flow-row { flex-direction: column; align-items: center; }
      .node { width: 100%; }
    }
  </style>
</head>
<body>

  <!-- HERO SECTION -->
  <header class="hero">
    <div class="hero-content">
      <div class="badge">Next-Gen Agentic Architecture</div>
      <h1>DSA AI Coach</h1>
      <p>
        An interactive, stateful AI mentoring platform powered by 
        <strong style="color: var(--primary-cyan);">LangGraph orchestration</strong>, 
        <strong style="color: var(--accent-purple);">Hybrid RAG</strong>, 
        <strong style="color: var(--accent-green);">PostgreSQL memory</strong>, and 
        <strong style="color: var(--accent-pink);">Local Qwen / Ollama</strong> LLMs.
      </p>
      
      <div class="nav-bar">
        <a href="#pipeline" class="nav-link">⚡ System Flow</a>
        <a href="#tools" class="nav-link">🛠️ Core Tools</a>
        <a href="#rag" class="nav-link">🔍 RAG Architecture</a>
        <a href="#react" class="nav-link">🔄 ReAct Loop</a>
        <a href="#docker" class="nav-link">🐳 Docker & Deploy</a>
      </div>
    </div>
  </header>

  <main class="container">

    <!-- 1. INTERACTIVE LIVE WORKFLOW SIMULATOR -->
    <section id="pipeline" style="margin-bottom: 4rem;">
      <h2 class="section-title">End-to-End Execution Flow</h2>
      <p class="section-desc">Click any component to trace the workflow logic across the system stack.</p>

      <div class="pipeline-container">
        <div class="interactive-nodes">
          
          <div class="flow-row">
            <div class="node" onclick="showNodeDetails('student')">
              <div class="node-title">👨‍💻 Student Request</div>
              <div class="node-subtitle">Streamlit UI (:8501)</div>
            </div>
          </div>

          <div class="node-arrow">↓</div>

          <div class="flow-row">
            <div class="node" onclick="showNodeDetails('router')">
              <div class="node-title">🧭 Router Node</div>
              <div class="node-subtitle">LangGraph State Router</div>
            </div>
          </div>

          <div class="node-arrow">↓</div>

          <div class="flow-row">
            <div class="node" onclick="showNodeDetails('problem_tool')">
              <div class="node-title">🎯 Problem Tool</div>
              <div class="node-subtitle">Topic / Level Selector</div>
            </div>
            <div class="node" onclick="showNodeDetails('hint_tool')">
              <div class="node-title">💡 Hint Tool</div>
              <div class="node-subtitle">3-Tier Progressive</div>
            </div>
            <div class="node" onclick="showNodeDetails('rag_tool')">
              <div class="node-title">📚 RAG Engine</div>
              <div class="node-subtitle">BM25 + Semantic + RRF</div>
            </div>
            <div class="node" onclick="showNodeDetails('code_tool')">
              <div class="node-title">🧪 Code Analysis</div>
              <div class="node-subtitle">AST / Complexity / Bugs</div>
            </div>
          </div>

          <div class="node-arrow">↓</div>

          <div class="flow-row">
            <div class="node" onclick="showNodeDetails('memory')">
              <div class="node-title">🧠 Persistent Memory</div>
              <div class="node-subtitle">PostgreSQL + pgvector</div>
            </div>
            <div class="node" onclick="showNodeDetails('react')">
              <div class="node-title">⚙️ ReAct Decision Gate</div>
              <div class="node-subtitle">Conditional Planner</div>
            </div>
            <div class="node" onclick="showNodeDetails('llm')">
              <div class="node-title">🦙 Qwen 2.5 Coder</div>
              <div class="node-subtitle">Ollama Local Inference</div>
            </div>
          </div>

        </div>

        <div id="output-box" class="dynamic-output-box">
          ✨ <strong>Interactive Console:</strong> Click any node above to inspect its active runtime behavior, state mutations, and inputs/outputs.
        </div>
      </div>
    </section>

    <!-- 2. CORE TOOLS SHOWCASE -->
    <section id="tools">
      <h2 class="section-title">5 Specialized AI Tools</h2>
      <p class="section-desc">Dedicated operational units coordinated via LangGraph execution graphs.</p>

      <div class="grid-5">
        <div class="card">
          <h3>🎯 Problem Tool</h3>
          <p>Dynamically selects DSA challenges based on difficulty, topic, and session history.</p>
          <div style="margin-top: 1rem;">
            <span class="tag tag-cyan">Dynamic Programming</span>
            <span class="tag tag-purple">Arrays</span>
            <span class="tag tag-green">Strings</span>
          </div>
        </div>

        <div class="card">
          <h3>💡 Hint Tool</h3>
          <p>Multi-tiered progressive assistance keeping the challenge active without giving away answers.</p>
          <ul>
            <li><strong>Level 1:</strong> Intuition</li>
            <li><strong>Level 2:</strong> Substructure</li>
            <li><strong>Level 3:</strong> Near-Code</li>
          </ul>
        </div>

        <div class="card">
          <h3>📚 RAG Tool</h3>
          <p>Grounded knowledge base explanations powered by structured Markdown documents.</p>
          <div style="margin-top: 1rem;">
            <span class="tag tag-amber">20 DP Docs</span>
            <span class="tag tag-cyan">RRF Ranker</span>
          </div>
        </div>

        <div class="card">
          <h3>🔍 Code Analysis</h3>
          <p>Diagnoses logic flaws, edge case failures, syntax problems, and calculates Big-O bounds.</p>
          <div style="margin-top: 1rem;">
            <span class="tag tag-pink" style="background: rgba(247,37,133,0.15); color: var(--accent-pink);">Time / Space</span>
            <span class="tag tag-green">Fix Hints</span>
          </div>
        </div>

        <div class="card">
          <h3>🧠 Memory Tool</h3>
          <p>Maintains continuity across conversation threads, attempt counts, and mastery states.</p>
          <div style="margin-top: 1rem;">
            <span class="tag tag-purple">PostgreSQL</span>
            <span class="tag tag-cyan">pgvector</span>
          </div>
        </div>
      </div>
    </section>

    <!-- 3. RAG ARCHITECTURE & RETRIEVAL PIPELINE -->
    <section id="rag">
      <h2 class="section-title">Hybrid Retrieval & Grounding (RAG)</h2>
      <p class="section-desc">Combines semantic vectors with exact lexical BM25 matching via Reciprocal Rank Fusion.</p>

      <div class="grid-2">
        <div class="card">
          <h3>Hybrid Search Architecture</h3>
          <p>Preventing hallucinations by constraining Qwen 2.5 Coder to curated DSA knowledge docs.</p>
          
          <div class="terminal" style="margin-top: 1rem; margin-bottom: 0;">
            <div class="terminal-header">
              <div class="dot dot-red"></div>
              <div class="dot dot-yellow"></div>
              <div class="dot dot-green"></div>
              <span class="terminal-title">rag_pipeline.py</span>
            </div>
            <pre><code><span class="token-comment"># Hybrid Retrieval + Reciprocal Rank Fusion (RRF)</span>
<span class="token-keyword">def</span> <span class="token-fn">retrieve_context</span>(query, k=<span class="token-accent">60</span>):
    sem_docs = semantic_search(query, top_k=<span class="token-accent">5</span>)
    bm25_docs = bm25_search(query, top_k=<span class="token-accent">5</span>)
    
    <span class="token-comment"># RRF Score Fusion</span>
    scores = calculate_rrf(sem_docs, bm25_docs, k)
    top_chunks = build_top_context(scores)
    
    <span class="token-keyword">return</span> rag_prompt.render(context=top_chunks)</code></pre>
          </div>
        </div>

        <div class="card">
          <h3>DP Knowledge Set (20 Built-in Docs)</h3>
          <div style="max-height: 280px; overflow-y: auto; padding-right: 0.5rem;">
            <ul style="display: grid; grid-template-columns: 1fr 1fr; gap: 0.4rem;">
              <li>House Robber</li>
              <li>Climbing Stairs</li>
              <li>Coin Change</li>
              <li>Longest Inc Subseq</li>
              <li>0/1 Knapsack</li>
              <li>Unbounded Knapsack</li>
              <li>Word Break</li>
              <li>Unique Paths</li>
              <li>Min Path Sum</li>
              <li>Edit Distance</li>
              <li>Longest Common Sub</li>
              <li>Target Sum</li>
              <li>Interleaving String</li>
              <li>Matrix Chain Mult</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- 4. REACT LOOP & INTERACTIVE TRACE -->
    <section id="react">
      <h2 class="section-title">Conditional ReAct Multi-Step Engine</h2>
      <p class="section-desc">Executes fast-paths for simple questions and ReAct iterative planning for complex multi-tool goals.</p>

      <div class="tab-container">
        <button class="tab-btn active" onclick="openTab(event, 'tab-simple')">⚡ Simple Request Flow</button>
        <button class="tab-btn" onclick="openTab(event, 'tab-react')">🔄 Multi-Step ReAct Request</button>
      </div>

      <div id="tab-simple" class="tab-content active">
        <div class="terminal">
          <div class="terminal-header">
            <div class="dot dot-red"></div><div class="dot dot-yellow"></div><div class="dot dot-green"></div>
            <span class="terminal-title">Query: "Give me a medium DP problem"</span>
          </div>
          <pre><code>[<span class="token-fn">Router</span>] ➡️ Selected Route: <span class="token-str">"PROBLEM"</span>
[<span class="token-fn">Problem Tool</span>] ➡️ Fetched: <span class="token-str">"Coin Change"</span> (ID: dp_003)
[<span class="token-fn">Memory</span>] ➡️ Recorded state: {problem: 'dp_003', status: 'in_progress'}
[<span class="token-keyword">Decision Gate</span>] ➡️ No further reasoning required ➔ <span class="token-accent">DIRECT RETURN</span>
<span class="token-comment"># Total Local LLM Latency Saved: ~1.8s</span></code></pre>
        </div>
      </div>

      <div id="tab-react" class="tab-content">
        <div class="terminal">
          <div class="terminal-header">
            <div class="dot dot-red"></div><div class="dot dot-yellow"></div><div class="dot dot-green"></div>
            <span class="terminal-title">Query: "Analyze my code and explain optimal approach"</span>
          </div>
          <pre><code>[<span class="token-fn">Router</span>] ➡️ Selected Initial Route: <span class="token-str">"CODE_ANALYSIS"</span>
[<span class="token-fn">Code Tool</span>] ➡️ Observation: <span class="token-accent">"O(2^N) recursion without memoization detected."</span>
[<span class="token-fn">Memory</span>] ➡️ Update attempt counters & observations
[<span class="token-fn">ReAct Gate</span>] ➡️ Multi-step detected ➔ Invoking <span class="token-keyword">Planner</span>
[<span class="token-fn">Planner</span>] ➡️ Next Action: <span class="token-str">"RAG_TOOL"</span> (Topic: 'Coin Change DP Optimal')
[<span class="token-fn">RAG Tool</span>] ➡️ Retrieved 500-chunk Memoization reference doc
[<span class="token-fn">Qwen 2.5 Coder</span>] ➡️ Synthesizing joint response: Code Fix + Grounded Explanation</code></pre>
        </div>
      </div>
    </section>

    <!-- 5. DOCKER & DEPLOYMENT ARCHITECTURE -->
    <section id="docker">
      <h2 class="section-title">Production Docker Networking</h2>
      <p class="section-desc">Containerized service isolation avoiding hard-coded machine configurations.</p>

      <div class="grid-2">
        <div class="card">
          <h3>Container Topology</h3>
          <ul>
            <li><strong>Frontend Container:</strong> Streamlit (:8501)</li>
            <li><strong>Backend Container:</strong> LangGraph + FastAPI (:2024)</li>
            <li><strong>Internal Docker Network:</strong> Communicates via <code>http://backend:2024</code></li>
            <li><strong>Host Bind:</strong> User accesses via <code>http://localhost:8501</code></li>
          </ul>
        </div>

        <div class="card">
          <h3>Quick Deployment Commands</h3>
          <div class="terminal" style="margin-bottom: 0;">
            <div class="terminal-header">
              <div class="dot dot-red"></div><div class="dot dot-yellow"></div><div class="dot dot-green"></div>
              <span class="terminal-title">bash / powershell</span>
            </div>
            <pre><code><span class="token-comment"># Pull local model & run containers</span>
ollama pull qwen2.5-coder:7b
cp .env.example .env
docker compose up -d

<span class="token-comment"># Verify service discovery</span>
docker compose ps</code></pre>
          </div>
        </div>
      </div>
    </section>

  </main>

  <footer>
    <p>DSA AI Coach • Built with Python, LangGraph, Ollama, PostgreSQL, pgvector & Streamlit</p>
  </footer>

  <script>
    const nodeData = {
      student: "👨‍💻 <strong>Student Interface:</strong> Interacts with the customized Streamlit UI (:8501), sending prompts, receiving progressive hints, or submitting code.",
      router: "🧭 <strong>Router Node:</strong> Inspects user intent and dispatches execution dynamically to specialized tool nodes without wasting LLM reasoning cycles.",
      problem_tool: "🎯 <strong>Problem Tool:</strong> Queries the problem bank (DP, Arrays, Strings) matching difficulty while excluding previously solved IDs.",
      hint_tool: "💡 <strong>Hint Tool:</strong> Evaluates persistent state and issues progressive hints (Conceptual ➔ Algorithmic ➔ Near-solution) iteratively.",
      rag_tool: "📚 <strong>RAG Engine:</strong> Loads documents, performs hybrid BM25 + all-MiniLM-L6-v2 search, fuses scores with RRF, and provides grounded context.",
      code_tool: "🧪 <strong>Code Analysis:</strong> Parses submitted code, evaluates time/space complexity, discovers edge-case bugs, and produces constructive guidance.",
      memory: "🧠 <strong>PostgreSQL + pgvector:</strong> Stores attempts, hints used, conversation history, problem ID, and session state reliably.",
      react: "⚙️ <strong>ReAct Gate:</strong> Decides whether to finish execution or trigger another tool cycle when requests require multiple complex steps.",
      llm: "🦙 <strong>Qwen 2.5 Coder (Ollama):</strong> Executes inference locally on the student's machine with zero external API fees and total privacy."
    };

    function showNodeDetails(key) {
      const box = document.getElementById("output-box");
      box.innerHTML = nodeData[key] || "Select a node to view runtime details.";
      
      document.querySelectorAll('.node').forEach(el => el.classList.remove('active'));
      event.currentTarget.classList.add('active');
    }

    function openTab(evt, tabName) {
      const tabcontents = document.getElementsByClassName("tab-content");
      for (let i = 0; i < tabcontents.length; i++) {
        tabcontents[i].classList.remove("active");
      }
      const tablinks = document.getElementsByClassName("tab-btn");
      for (let i = 0; i < tablinks.length; i++) {
        tablinks[i].classList.remove("active");
      }
      document.getElementById(tabName).classList.add("active");
      evt.currentTarget.classList.add("active");
    }
  </script>
</body>
</html>
