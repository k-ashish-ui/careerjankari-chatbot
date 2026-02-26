"""
Career Jankari Chatbot - Lightweight Backend (No dependencies)
Perfect for free hosting on Render, Heroku, etc.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Allow requests from any domain

# Knowledge Base
KNOWLEDGE_BASE = {
    "iits": {
        "keywords": ["iit", "indian institute of technology", "jee advanced", "iit madras", "iit delhi", "iit bombay"],
        "info": """**IITs (Indian Institutes of Technology)**

📚 **Key Facts:**
• Total IITs: 23 across India
• Admission: JEE Advanced exam
• Top 3: IIT Madras (#1), IIT Delhi (#2), IIT Bombay (#3)
• Average Package: ₹15-20 LPA
• Highest Packages: ₹1+ Crore (International offers)

🎓 **Popular Branches:**
1. Computer Science & Engineering (highest cutoff)
2. Electrical Engineering  
3. Mechanical Engineering
4. Aerospace Engineering

📊 **JEE Advanced Cutoff 2024:**
• General (OPEN): Top 250-10,000 rank depending on IIT/branch
• OBC-NCL: ~1.5x relaxation
• SC: ~2.5x relaxation
• ST: ~3x relaxation

💼 **Top Recruiters:**
Google, Microsoft, Amazon, Goldman Sachs, McKinsey"""
    },
    
    "nits": {
        "keywords": ["nit", "national institute of technology", "jee main", "nit trichy", "nit surathkal", "nit warangal"],
        "info": """**NITs (National Institutes of Technology)**

📚 **Key Facts:**
• Total NITs: 31 across India
• Admission: JEE Main exam
• Top 3: NIT Trichy (#9), NIT Surathkal (#15), NIT Warangal (#23)
• Average Package: ₹8-12 LPA
• Highest Packages: ₹40-60 LPA

🎓 **Popular Branches:**
1. Computer Science & Engineering
2. Electronics & Communication
3. Electrical Engineering
4. Mechanical Engineering

📊 **JEE Main Cutoff 2024:**
• General (OPEN): 15,000-95,000 rank (varies by NIT)
• Home State: Lower cutoffs (~20-30% easier)
• Other State: Higher cutoffs
• OBC/SC/ST: Significant relaxation available

💡 **Pro Tip:**
Top NITs (Trichy, Surathkal, Warangal) are often better than newer IITs!"""
    },
    
    "iiits": {
        "keywords": ["iiit", "indian institute of information technology", "iiit hyderabad", "iiit bangalore", "iiit delhi"],
        "info": """**IIITs (Indian Institutes of Information Technology)**

📚 **Key Facts:**
• Focus: IT, CS, and Electronics specialization
• Top IIITs: IIIT Hyderabad, IIIT Bangalore, IIIT Delhi
• Average Package: ₹10-15 LPA
• Strong industry partnerships

🏆 **IIIT Hyderabad (Most Prestigious):**
• Often ranked with top IITs
• Research-focused institution
• Cutoffs similar to IIT Bombay/Delhi for CSE
• Average Package: ₹20+ LPA

📊 **Admission:**
• Most IIITs: JEE Main
• IIIT Hyderabad: JEE Main + DASA
• Some have separate entrance exams

💡 **Advantage:**
Specialized IT/CS curriculum, better than general engineering colleges"""
    },
    
    "josaa": {
        "keywords": ["josaa", "counseling", "counselling", "choice filling", "seat allocation", "rounds"],
        "info": """**JoSAA (Joint Seat Allocation Authority) Counseling**

📋 **Complete Process:**

**Step 1: Registration**
• After JEE results announced
• Register on josaa.nic.in
• Pay registration fee (~₹2000)

**Step 2: Choice Filling**
• Fill 50-100 college-branch combinations
• Order by preference (most wanted first)
• Can change anytime before locking

**Step 3: Mock Allocation**
• Practice round to see likely result
• No seat allotment, just preview

**Step 4: Seat Allocation (6 Rounds)**
• Round 1-5: Regular allocation
• Round 6: Final/Special round
• Results announced every few days

**Step 5: Accept/Freeze/Slide**
• Accept: Happy with seat, continue for upgrades
• Freeze: Lock this seat, stop further rounds
• Slide: Continue for better options

📄 **Documents Required:**
✓ JEE scorecard (Advanced/Main)
✓ 10th & 12th marksheets
✓ Category certificate (if applicable)
✓ Domicile certificate (for home state quota)
✓ Aadhar card
✓ Passport photos

💡 **Pro Tips:**
• Fill 80-100 choices minimum
• Mix safe, moderate, and dream colleges
• Home state quota = easier admission for NITs
• Don't freeze too early - wait for upgrades!"""
    },
    
    "placement": {
        "keywords": ["placement", "package", "salary", "job", "companies", "recruit", "average package"],
        "info": """**College Placements in India (2024)**

💼 **IITs:**
• Average Package: ₹15-20 LPA
• Highest Package: ₹1-2.5 Crore
• Top Recruiters: Google, Microsoft, Amazon, Goldman Sachs
• Placement Rate: 90-95%
• International offers: Yes (USA, Singapore, Europe)

💼 **NITs:**
• Average Package: ₹8-12 LPA
• Highest Package: ₹40-60 LPA
• Top Recruiters: Microsoft, Amazon, Samsung, Qualcomm
• Placement Rate: 80-90%
• International offers: Limited

💼 **IIITs:**
• Average Package: ₹10-15 LPA
• Highest Package: ₹50+ LPA
• Top Recruiters: Google, Amazon, Adobe, Flipkart
• Placement Rate: 85-90%

🏢 **Top Recruiting Companies (Overall):**
1. Microsoft (offers: ₹40-45 LPA)
2. Google (offers: ₹30-50 LPA)
3. Amazon (offers: ₹28-44 LPA)
4. Goldman Sachs (offers: ₹30-60 LPA)
5. Adobe (offers: ₹25-35 LPA)

📊 **Branch-wise Average (Top Colleges):**
• CSE/IT: ₹15-25 LPA
• ECE: ₹10-15 LPA
• EE: ₹10-14 LPA
• Mechanical: ₹8-12 LPA
• Civil: ₹6-10 LPA

⚠️ **Note:** Actual packages vary significantly by:
- College tier (IIT > NIT > Private)
- Branch (CS >> Others)
- Student's skills and performance
- Market conditions"""
    },
    
    "cutoff": {
        "keywords": ["cutoff", "closing rank", "opening rank", "rank required", "what rank"],
        "info": """**Understanding College Cutoffs**

📊 **What are Cutoffs?**
• **Opening Rank:** Best student who got admission
• **Closing Rank:** Last student who got admission

**Example: IIT Bombay CSE 2024**
• Opening Rank: 1 (AIR 1 got admission!)
• Closing Rank: 66 (AIR 66 was the last)
• Meaning: Only top 66 students in India got this seat

📈 **Cutoff Trends:**
• Decrease with each round (spots fill up)
• Vary by category:
  - OPEN (General): Highest cutoff
  - OBC-NCL: ~1.5x higher rank allowed
  - SC: ~2.5x higher rank allowed
  - ST: ~3x higher rank allowed
  - EWS: Similar to OPEN, slightly relaxed

**Example:**
If closing rank for OPEN = 1000
Then approximate cutoffs:
• OBC-NCL: ~1500
• SC: ~2500
• ST: ~3000

📍 **Home State vs Other State (NITs only):**
• Home State (HS): Easier cutoff (~70% seats)
• Other State (OS): Harder cutoff (~30% seats)

💡 **Safety Margin:**
Your rank should be at least 80% of closing rank for safety
• Closing rank: 5000 → You need: 4000 or better
• Closing rank: 10000 → You need: 8000 or better

🔍 **Where to Check:**
• Official: josaa.nic.in (after each round)
• Historical: Check previous year trends"""
    },
    
    "branches": {
        "keywords": ["branch", "stream", "cse", "computer science", "ece", "electronics", "mechanical", "civil", "electrical", "which branch"],
        "info": """**Engineering Branches - Complete Guide**

💻 **1. Computer Science & Engineering (CSE)**
• Most popular, highest demand
• Average Package: ₹12-25 LPA
• What you'll learn: Programming, AI/ML, Web Dev, Data Structures
• Career: Software Engineer, Data Scientist, ML Engineer
• Cutoff: Highest among all branches
• Best for: Coding lovers, problem solvers

📡 **2. Electronics & Communication (ECE)**
• Hardware + Software mix
• Average Package: ₹8-15 LPA
• What you'll learn: Circuit design, Signal processing, Communication systems
• Career: Chip design, Telecom, Software (many switch to IT)
• Best for: Those interested in how devices work

⚡ **3. Electrical Engineering (EE)**
• Power systems & electronics
• Average Package: ₹8-12 LPA
• What you'll learn: Power systems, Control systems, Machines
• Career: Core electrical companies, PSUs, Software
• Best for: Those interested in power/energy sector

⚙️ **4. Mechanical Engineering**
• Traditional, versatile
• Average Package: ₹6-10 LPA
• What you'll learn: Thermodynamics, Mechanics, Manufacturing
• Career: Automobile, Manufacturing, Analytics (many switch to IT)
• Best for: Those interested in machines/manufacturing

🏗️ **5. Civil Engineering**
• Infrastructure, construction
• Average Package: ₹5-8 LPA
• What you'll learn: Structures, Surveying, Transportation
• Career: Construction, Government jobs, Infrastructure
• Best for: Those interested in building/infrastructure

🚀 **Emerging Branches:**
• Artificial Intelligence & ML: ₹15-30 LPA
• Data Science: ₹12-25 LPA
• Cyber Security: ₹10-20 LPA

💡 **How to Choose:**
1. **Passion:** What interests you most?
2. **Placements:** CSE > ECE > EE > Mech > Civil
3. **Flexibility:** CSE/ECE easier to switch careers
4. **Difficulty:** CSE cutoffs highest, Civil lowest

⚖️ **IIT vs Branch Dilemma:**
• IIT tag matters, but branch matters MORE
• Better: Top NIT CSE > Lower IIT Civil
• Reason: Career prospects better in CS"""
    },
    
    "fees": {
        "keywords": ["fees", "cost", "fee structure", "scholarship", "loan", "expensive", "how much"],
        "info": """**Engineering College Fees & Financial Aid**

💰 **IITs (Annual Fees):**
• Tuition: ₹2.0-2.5 Lakh/year
• Hostel: ₹15,000-30,000/year
• Mess: ₹30,000-40,000/year
• **Total: ~₹2.5-3 Lakh/year**
• **4-Year Total: ₹10-12 Lakh**

💰 **NITs (Annual Fees):**
• Tuition: ₹1.5-2 Lakh/year
• Hostel: ₹10,000-25,000/year
• Mess: ₹25,000-35,000/year
• **Total: ~₹2-2.5 Lakh/year**
• **4-Year Total: ₹8-10 Lakh**

💰 **Private Colleges:**
• Tier 1 (BITS, VIT, JIIT): ₹3-5 Lakh/year
• Tier 2: ₹1.5-3 Lakh/year
• Tier 3: ₹50,000-1.5 Lakh/year

🎓 **Scholarships Available:**

**1. Merit-Based:**
• Institute scholarships (₹50,000-2 Lakh/year)
• Top performers get fee waivers
• Based on JEE rank or college GPA

**2. Need-Based:**
• For family income < ₹5 Lakh/year
• Can cover 100% fees
• Apply at college after admission

**3. Government Scholarships:**
• SC/ST/OBC: Various schemes (₹30,000-50,000/year)
• EWS: ₹50,000/year
• State scholarships: Vary by state

**4. External Scholarships:**
• INSPIRE Scholarship: ₹80,000/year
• Various corporate scholarships
• Apply separately

🏦 **Education Loans:**
• Available from all major banks
• Up to ₹20 Lakh easily sanctioned
• Interest Rate: 8-12% per annum
• Repayment: Starts after course + 1 year
• Collateral: Not needed for loans < ₹7.5 Lakh

**Popular Banks:**
• SBI: Up to ₹1.5 Crore
• HDFC: Up to ₹20 Lakh
• ICICI: Up to ₹20 Lakh

💡 **Pro Tips:**
• IITs/NITs have financial aid - no one leaves due to fees
• Apply for scholarships immediately after admission
• Education loans have tax benefits (Section 80E)
• Many students get fee waiver based on family income"""
    },
    
    "compare": {
        "keywords": ["iit vs nit", "vs", "compare", "better", "difference between"],
        "info": """**IIT vs NIT - Detailed Comparison**

🏆 **Brand Value:**
• IITs: Higher prestige globally
• NITs: Good reputation nationally
• Winner: IITs

💼 **Placements:**
• IITs: ₹15-20 LPA average, ₹1+ Cr highest
• NITs: ₹8-12 LPA average, ₹40-60 L highest
• Winner: IITs

🎓 **Admission:**
• IITs: JEE Advanced (harder, ~1.5 Lakh appear)
• NITs: JEE Main (easier, ~9 Lakh appear)
• Easier to get into: NITs

🌟 **Quality of Education:**
• IITs: Better faculty, research facilities
• NITs: Good, but varies by NIT
• Winner: IITs

👥 **Peer Group:**
• IITs: Very competitive students
• NITs: Good students, less competitive
• Winner: IITs

💰 **Fees:**
• IITs: ₹10-12 Lakh (4 years)
• NITs: ₹8-10 Lakh (4 years)
• Cheaper: NITs (slightly)

📍 **Campus & Infrastructure:**
• IITs: Excellent campuses
• NITs: Good, varies by NIT
• Winner: IITs

⚖️ **The Bottom Line:**

**When to choose IIT:**
✅ You cleared JEE Advanced
✅ Want international opportunities
✅ Research-oriented career
✅ Best possible brand value

**When to choose NIT:**
✅ Didn't qualify for JEE Advanced
✅ Good branch in top NIT (Trichy, Surathkal)
✅ Home state advantage
✅ Want lower competition

**Important Rule:**
🎯 **Top NIT CSE > Lower IIT Civil**
Branch matters MORE than college tag for placements!

**Hierarchy (Rough):**
1. Top IITs (Bombay, Delhi, Madras) - Any branch
2. Next IITs + Top NITs CSE
3. Top NITs good branches + Lower IITs CSE
4. Mid NITs CSE + Lower IITs other branches
5. Mid NITs other branches"""
    }
}

class ChatBot:
    def __init__(self):
        pass
    
    def find_topic(self, query):
        """Find which topic matches the query"""
        query_lower = query.lower()
        
        # Check each topic's keywords
        for topic, data in KNOWLEDGE_BASE.items():
            for keyword in data["keywords"]:
                if keyword in query_lower:
                    return topic
        
        # Check for comparison queries
        if any(word in query_lower for word in ["vs", "versus", "compare", "difference", "better"]):
            if ("iit" in query_lower or "nit" in query_lower):
                return "compare"
        
        return None
    
    def get_response(self, query):
        """Get chatbot response for a query"""
        
        # Handle greetings
        greetings = ["hi", "hello", "hey", "namaste", "hii", "hlo"]
        if any(greet in query.lower().split() for greet in greetings):
            return {
                "response": """👋 **Hello! Welcome to Career Jankari!**

I'm your AI college counselor. I can help you with:

📚 **College Information**
• IITs, NITs, IIITs details
• Admission process & cutoffs
• Placements & packages

🎯 **Guidance**
• JoSAA counseling
• Branch selection
• IIT vs NIT comparison
• Fees & scholarships

**What would you like to know?**

*Try asking: "Tell me about IITs" or "How does JoSAA work?"*""",
                "type": "greeting"
            }
        
        # Find topic
        topic = self.find_topic(query)
        
        if topic and topic in KNOWLEDGE_BASE:
            return {
                "response": KNOWLEDGE_BASE[topic]["info"],
                "type": "knowledge",
                "topic": topic
            }
        
        # Default response
        return {
            "response": """I'm not sure about that specific question. 😅

**I can help you with:**

📚 **Colleges:** IITs, NITs, IIITs
💼 **Placements:** Packages, companies, statistics
✍️ **JoSAA:** Counseling process, rounds, tips
🎯 **Branches:** CSE, ECE, EE, Mechanical, Civil
💰 **Fees:** Costs, scholarships, loans
⚖️ **Comparisons:** IIT vs NIT, branch selection

**Try asking:**
• "Tell me about IITs"
• "What are NIT placements?"
• "How does JoSAA counseling work?"
• "IIT vs NIT comparison"
• "Which branch should I choose?"

Or visit **careerjankari.com** for detailed guides!""",
            "type": "fallback"
        }

# Initialize chatbot
chatbot = ChatBot()

@app.route('/')
def index():
    """Health check endpoint"""
    return jsonify({
        'status': 'running',
        'bot': 'Career Jankari AI Assistant',
        'version': '1.0',
        'message': 'Chatbot API is running! Use POST /api/chat to interact.'
    })

@app.route('/api/chat', methods=['POST'])
def chat():
    """Main chat endpoint"""
    try:
        data = request.json
        query = data.get('message', '').strip()
        
        if not query:
            return jsonify({'error': 'No message provided'}), 400
        
        # Get response from chatbot
        response = chatbot.get_response(query)
        
        return jsonify(response)
    
    except Exception as e:
        return jsonify({
            'error': 'Something went wrong',
            'details': str(e)
        }), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check"""
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🤖 Career Jankari Chatbot - Lightweight Backend")
    print("="*60)
    print("\n✅ Server starting...")
    print("📍 API: http://localhost:5001")
    print("💬 Endpoint: POST /api/chat")
    print("\n🌐 Ready for deployment!")
    print("="*60 + "\n")
    
    # Use PORT from environment variable (Render provides this)
    import os
    port = int(os.environ.get('PORT', 5001))
    app.run(host='0.0.0.0', port=port, debug=False)
