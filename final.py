import re
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

# ============================
# 🔹 ADMISSION Q&A DATABASE
# 👉 ADD / EDIT QUESTIONS HERE ONLY
# ============================
intent_database = {
    "courses": {
        "keywords": ["course", "courses", "branch", "branches", "be", "diploma"],
        "response": "The college offers B.E. courses in Computer Engineering, IT, AI & Data Science, and Electronics & Telecommunication. Diploma courses include Computer, IT, and Electronics Engineering."
    },
    "admission": {
        "keywords": ["admission", "apply", "process", "cap", "round"],
        "response": "Admission is done through the Centralized Admission Process (CAP) conducted by the State Government."
    },
    "eligibility": {
        "keywords": ["eligibility", "eligible", "criteria", "qualification"],
        "response": "For B.E., candidates must pass 10+2 with Physics & Mathematics. For Diploma, candidates must pass 10th as per MSBTE norms."
    },
    "documents": {
        "keywords": ["documents", "certificate", "marksheet", "required"],
        "response": "Required documents include mark sheets, leaving certificate, domicile certificate, caste certificate (if applicable), income certificate, and entrance exam scorecard."
    },
    "fees": {
        "keywords": ["fees", "fee", "cost", "payment"],
        "response": "Fee structure varies by course and category. Please refer to the official admission notification."
    },
    "placement": {
        "keywords": ["placement", "job", "package"],
        "response": "Yes, the college provides placement assistance and career guidance."
    },
    "hostel": {
        "keywords": ["hostel", "stay", "accommodation"],
        "response": "Hostel facilities are subject to availability. Please contact the college administration."
    },
    "location": {
        "keywords": ["location", "where", "address"],
        "response": "M. H. Saboo Siddik College of Engineering is located at Byculla, Mumbai."
    },
    "percentage_query": {
        "keywords": ["percentage", "percent", "%", "marks", "score"],
        "response": (
            "Admission is NOT decided only by percentage. It depends on entrance exam score (JEE/CET), "
            "category, CAP round, seat availability, and college cut-off. "
            "Students with 60–70% may get admission in later CAP rounds depending on merit and category."
        )
    },
    "chance_of_admission": {
        "keywords": ["70", "60", "65", "68", "72", "chance", "possible", "get admission"],
        "response": (
            "There is no fixed percentage for guaranteed admission. If your score is around 60–70%, "
            "you MAY get admission in later CAP rounds depending on cut-off, category, and seat availability. "
            "Choice filling and CAP round performance are very important."
        )
    },
    "cutoff": {
        "keywords": ["cutoff", "cut off", "merit", "rank"],
        "response": (
            "Cut-offs vary every year based on number of applicants, difficulty of entrance exam, "
            "category, and available seats. Official cut-offs are published after each CAP round by the State CET Cell."
        )
    },
    "cap_round_system": {
        "keywords": ["cap", "cap round", "centralized", "rounds", "allotment"],
        "response": (
            "The MU CAP system includes online registration, merit list publication, choice filling, "
            "seat allotment through CAP rounds (Round 1, 2, 3), document verification, and final admission confirmation."
        )
    },
    "minority": {
        "keywords": ["minority", "minority quota", "muslim", "quota"],
        "response": (
            "M. H. Saboo Siddik College of Engineering is a minority institution. "
            "Eligible minority candidates may get benefit as per government rules and CAP guidelines."
        )
    },
    "open_category": {
        "keywords": ["open", "general", "open category"],
        "response": (
            "Open category admissions are purely merit-based through CAP rounds. "
            "Cut-offs are usually higher compared to reserved or minority categories."
        )
    },
    "tfws": {
        "keywords": ["tfws", "ews", "economically"],
        "response": (
            "TFWS seats are available for eligible students as per government norms. "
            "Admission is based on merit, income criteria, and CAP allotment."
        )
    },
    "vacancy_round": {
        "keywords": ["spot", "vacancy", "late admission"],
        "response": (
            "If seats remain vacant after CAP rounds, institutes may conduct vacancy or spot rounds as per rules. "
            "Students must regularly check official notifications."
        )
    },
}

# ============================ 
# 🔹 CHATBOT RESPONSE LOGIC
# ============================
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    return text

def get_bot_response(user_message):
    user_message = clean_text(user_message)
    user_words = set(user_message.split())
    
    for intent in intent_database.values():
        if user_words & set(intent["keywords"]):
            return intent["response"]
    
    return (
        "I can help with admission process, courses, eligibility, documents, CAP rounds, "
        "cut-offs, percentage queries, minority quota, and placements. Please ask a relevant question."
    )

# ============================
# 🔹 HOME ROUTE
# ============================
@app.route("/")
def home():
    # Collect all unique keywords from database
    all_keywords = []
    for intent_name, intent_data in intent_database.items():
        for keyword in intent_data["keywords"]:
            all_keywords.append({
                "text": keyword,
                "intent": intent_name
            })
    
    # Create keyword HTML for background
    keyword_html = ""
    for kw in all_keywords:
        keyword_html += f'<span class="floating-keyword" data-intent="{kw["intent"]}">{kw["text"]}</span>'
    
    return render_template_string("""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MHSSCE Admission Bot</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            overflow-x: hidden;
            position: relative;
            min-height: 100vh;
        }
        
        /* Animated Keywords Background */
        .keywords-background {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            overflow: hidden;
            z-index: 1;
            pointer-events: none;
        }
        
        .floating-keyword {
            position: absolute;
            color: rgba(255, 255, 255, 0.12);
            font-size: 18px;
            font-weight: 600;
            white-space: nowrap;
            cursor: pointer;
            pointer-events: all;
            transition: all 0.3s ease;
            animation: float linear infinite;
        }
        
        .floating-keyword:hover {
            color: rgba(255, 255, 255, 0.9);
            transform: scale(1.4);
            text-shadow: 0 0 20px rgba(255, 255, 255, 0.8);
        }
        
        @keyframes float {
            0% {
                transform: translateX(-100px);
            }
            100% {
                transform: translateX(calc(100vw + 100px));
            }
        }
        
        .container {
            position: relative;
            z-index: 2;
            max-width: 900px;
            margin: 0 auto;
            padding: 20px;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }
        
        /* Chat Panel */
        .chat-panel {
            background: rgba(255, 255, 255, 0.98);
            backdrop-filter: blur(20px);
            border-radius: 25px;
            padding: 40px;
            box-shadow: 0 30px 80px rgba(0, 0, 0, 0.4);
            display: flex;
            flex-direction: column;
            height: 85vh;
            max-height: 800px;
            animation: fadeInScale 0.5s ease;
        }
        
        @keyframes fadeInScale {
            from {
                opacity: 0;
                transform: scale(0.9);
            }
            to {
                opacity: 1;
                transform: scale(1);
            }
        }
        
        .chat-header {
            text-align: center;
            padding-bottom: 25px;
            border-bottom: 3px solid #667eea;
            margin-bottom: 25px;
        }
        
        .chat-header h2 {
            background: linear-gradient(135deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            font-size: 36px;
            margin-bottom: 10px;
            font-weight: 800;
        }
        
        .college-name {
            color: #555;
            font-size: 16px;
            font-weight: 600;
            margin-bottom: 8px;
        }
        
        .status {
            color: #22c55e;
            font-size: 14px;
            font-weight: 600;
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }
        
        .status-dot {
            width: 8px;
            height: 8px;
            background: #22c55e;
            border-radius: 50%;
            animation: pulse 2s ease-in-out infinite;
        }
        
        @keyframes pulse {
            0%, 100% {
                opacity: 1;
                transform: scale(1);
            }
            50% {
                opacity: 0.5;
                transform: scale(1.2);
            }
        }
        
        .chat-box {
            flex: 1;
            overflow-y: auto;
            padding: 25px;
            background: linear-gradient(to bottom, #f8f9ff, #ffffff);
            border-radius: 20px;
            margin-bottom: 20px;
            scroll-behavior: smooth;
        }
        
        .chat-box::-webkit-scrollbar {
            width: 8px;
        }
        
        .chat-box::-webkit-scrollbar-track {
            background: #f1f1f1;
            border-radius: 10px;
        }
        
        .chat-box::-webkit-scrollbar-thumb {
            background: linear-gradient(135deg, #667eea, #764ba2);
            border-radius: 10px;
        }
        
        .message {
            margin: 20px 0;
            display: flex;
            align-items: flex-start;
            gap: 12px;
            animation: slideIn 0.4s ease;
        }
        
        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .bot-message {
            justify-content: flex-start;
        }
        
        .user-message {
            justify-content: flex-end;
        }
        
        .bot-avatar {
            width: 40px;
            height: 40px;
            background: linear-gradient(135deg, #667eea, #764ba2);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 20px;
            flex-shrink: 0;
            animation: bounce 2s ease-in-out infinite;
        }
        
        @keyframes bounce {
            0%, 100% {
                transform: translateY(0);
            }
            50% {
                transform: translateY(-5px);
            }
        }
        
        .user-avatar {
            width: 40px;
            height: 40px;
            background: linear-gradient(135deg, #f093fb, #f5576c);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 20px;
            flex-shrink: 0;
        }
        
        .message-content {
            max-width: 70%;
            padding: 18px 24px;
            border-radius: 20px;
            font-size: 15px;
            line-height: 1.6;
            position: relative;
        }
        
        .bot-message .message-content {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            border-bottom-left-radius: 5px;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        }
        
        .user-message .message-content {
            background: white;
            color: #333;
            border-bottom-right-radius: 5px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
            border: 2px solid #f0f0f0;
        }
        
        .quick-buttons {
            display: flex;
            gap: 12px;
            margin-bottom: 20px;
            flex-wrap: wrap;
            justify-content: center;
        }
        
        .quick-btn {
            padding: 12px 24px;
            background: white;
            border: 2px solid #667eea;
            color: #667eea;
            border-radius: 25px;
            cursor: pointer;
            font-size: 14px;
            font-weight: 600;
            transition: all 0.3s ease;
            box-shadow: 0 4px 10px rgba(102, 126, 234, 0.2);
        }
        
        .quick-btn:hover {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            transform: translateY(-3px);
            box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
        }
        
        .quick-btn:active {
            transform: translateY(-1px);
        }
        
        .typing-indicator {
            display: none;
            align-items: center;
            gap: 12px;
            padding: 18px 24px;
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            border-radius: 20px;
            border-bottom-left-radius: 5px;
            max-width: fit-content;
            margin: 20px 0;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        }
        
        .typing-indicator.active {
            display: flex;
            animation: slideIn 0.4s ease;
        }
        
        .typing-dots {
            display: flex;
            gap: 4px;
        }
        
        .typing-dot {
            width: 8px;
            height: 8px;
            background: white;
            border-radius: 50%;
            animation: typingBounce 1.4s ease-in-out infinite;
        }
        
        .typing-dot:nth-child(2) {
            animation-delay: 0.2s;
        }
        
        .typing-dot:nth-child(3) {
            animation-delay: 0.4s;
        }
        
        @keyframes typingBounce {
            0%, 60%, 100% {
                transform: translateY(0);
            }
            30% {
                transform: translateY(-10px);
            }
        }
        
        .input-area {
            display: flex;
            gap: 12px;
            align-items: center;
        }
        
        #userInput {
            flex: 1;
            padding: 18px 24px;
            border: 2px solid #e5e7eb;
            border-radius: 30px;
            font-size: 15px;
            outline: none;
            transition: all 0.3s ease;
            background: white;
        }
        
        #userInput:focus {
            border-color: #667eea;
            box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.1);
            transform: translateY(-2px);
        }
        
        #sendBtn {
            padding: 18px 35px;
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            border: none;
            border-radius: 30px;
            font-size: 15px;
            font-weight: 700;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        }
        
        #sendBtn:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.5);
        }
        
        #sendBtn:active {
            transform: translateY(-1px);
        }
        
        @media (max-width: 768px) {
            .container {
                padding: 10px;
            }
            
            .chat-panel {
                padding: 20px;
                height: 90vh;
            }
            
            .chat-header h2 {
                font-size: 28px;
            }
            
            .message-content {
                max-width: 85%;
            }
            
            .quick-buttons {
                gap: 8px;
            }
            
            .quick-btn {
                padding: 10px 18px;
                font-size: 13px;
            }
        }
    </style>
</head>
<body>
    <!-- Animated Keywords Background -->
    <div class="keywords-background" id="keywordsBg">
        {{ keyword_html|safe }}
    </div>
    
    <div class="container">
        <!-- Chat Panel -->
        <div class="chat-panel">
            <div class="chat-header">
                <h2>🎓 MHSSCE Admission Bot</h2>
                <p class="college-name">M.H. Saboo Siddik College of Engineering</p>
                <p class="status">
                    <span class="status-dot"></span>
                    Online & Ready to Help
                </p>
            </div>
            
            <div class="chat-box" id="chatBox">
                <div class="message bot-message">
                    <div class="bot-avatar">🤖</div>
                    <div class="message-content">
                        Hey there! 👋 Welcome to MHSSCE! I'm your admission buddy and I'm here to help you with everything about courses, eligibility, documents, CAP rounds, and more. 
                        <br><br>
                        💡 <strong>Pro tip:</strong> Click on any floating keyword in the background to ask about it!
                        <br><br>
                        What would you like to know? 🎯
                    </div>
                </div>
            </div>
            
            <div class="quick-buttons">
                <button class="quick-btn" onclick="sendQuickMessage('courses')">📚 Courses</button>
                <button class="quick-btn" onclick="sendQuickMessage('eligibility')">📝 Eligibility</button>
                <button class="quick-btn" onclick="sendQuickMessage('documents')">📄 Documents</button>
                <button class="quick-btn" onclick="sendQuickMessage('fees')">💰 Fees</button>
            </div>
            
            <div class="input-area">
                <input type="text" id="userInput" placeholder="Type your question here..." 
                       onkeypress="if(event.key==='Enter') sendMessage()">
                <button id="sendBtn" onclick="sendMessage()">Send 🚀</button>
            </div>
        </div>
    </div>
    
    <script>
        // Initialize floating keywords with random positions and speeds
        function initializeKeywords() {
            const keywords = document.querySelectorAll('.floating-keyword');
            keywords.forEach((keyword, index) => {
                const row = Math.floor(index / 5);
                const topPosition = (row * 80) + Math.random() * 60;
                keyword.style.top = topPosition + 'px';
                keyword.style.left = '-100px';
                
                const duration = 15 + Math.random() * 20;
                keyword.style.animationDuration = duration + 's';
                keyword.style.animationDelay = Math.random() * 10 + 's';
                
                // Add click event
                keyword.addEventListener('click', function() {
                    const intent = this.getAttribute('data-intent');
                    sendQuickMessage(this.textContent.trim());
                });
            });
        }
        
        // Typing effect for bot messages
        function typeMessage(element, text, speed = 30) {
            let index = 0;
            element.innerHTML = '';
            
            function type() {
                if (index < text.length) {
                    element.innerHTML += text.charAt(index);
                    index++;
                    setTimeout(type, speed);
                }
            }
            
            type();
        }
        
        // Send message function
        function sendMessage() {
            const input = document.getElementById('userInput');
            const message = input.value.trim();
            
            if (message === '') return;
            
            addUserMessage(message);
            input.value = '';
            
            showTypingIndicator();
            
            fetch('/get', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({msg: message})
            })
            .then(response => response.json())
            .then(data => {
                setTimeout(() => {
                    hideTypingIndicator();
                    addBotMessage(data.reply);
                }, 1500 + Math.random() * 1000); // Random delay for natural feel
            });
        }
        
        function sendQuickMessage(msg) {
            document.getElementById('userInput').value = msg;
            sendMessage();
        }
        
        function addUserMessage(message) {
            const chatBox = document.getElementById('chatBox');
            const msgDiv = document.createElement('div');
            msgDiv.className = 'message user-message';
            msgDiv.innerHTML = `
                <div class="message-content">${message}</div>
                <div class="user-avatar">👤</div>
            `;
            chatBox.appendChild(msgDiv);
            chatBox.scrollTop = chatBox.scrollHeight;
        }
        
        function addBotMessage(message) {
            const chatBox = document.getElementById('chatBox');
            const msgDiv = document.createElement('div');
            msgDiv.className = 'message bot-message';
            
            const contentDiv = document.createElement('div');
            contentDiv.className = 'message-content';
            
            msgDiv.innerHTML = '<div class="bot-avatar">🤖</div>';
            msgDiv.appendChild(contentDiv);
            
            chatBox.appendChild(msgDiv);
            
            // Typing effect
            typeMessage(contentDiv, message, 20);
            
            chatBox.scrollTop = chatBox.scrollHeight;
        }
        
        function showTypingIndicator() {
            const chatBox = document.getElementById('chatBox');
            const typingDiv = document.createElement('div');
            typingDiv.className = 'typing-indicator active';
            typingDiv.id = 'typingIndicator';
            typingDiv.innerHTML = `
                <div class="bot-avatar">🤖</div>
                <div style="display: flex; align-items: center; gap: 10px;">
                    <span>Typing</span>
                    <div class="typing-dots">
                        <div class="typing-dot"></div>
                        <div class="typing-dot"></div>
                        <div class="typing-dot"></div>
                    </div>
                </div>
            `;
            chatBox.appendChild(typingDiv);
            chatBox.scrollTop = chatBox.scrollHeight;
        }
        
        function hideTypingIndicator() {
            const indicator = document.getElementById('typingIndicator');
            if (indicator) {
                indicator.remove();
            }
        }
        
        // Initialize on page load
        window.onload = initializeKeywords;
    </script>
</body>
</html>
    """, keyword_html=keyword_html)

# ============================
# 🔹 CHAT ROUTE
# ============================
@app.route("/get", methods=["POST"])
def chat():
    user_message = request.json["msg"]
    reply = get_bot_response(user_message)
    return jsonify({"reply": reply})

# ============================
# 🔹 RUN APP
# ============================
if __name__ == "__main__":
    app.run(debug=True)
    