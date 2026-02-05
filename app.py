import re
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

# ============================
# 🔹 ADMISSION Q&A DATABASE
# 👉 ADD / EDIT QUESTIONS HERE ONLY
# ============================
qa_database = {
   "what is the name of the college": "The name of the college is M. H. Saboo Siddik College of Engineering.",

    "which university is the college affiliated to": "M. H. Saboo Siddik College of Engineering is affiliated to the University of Mumbai.",

    "where is m h saboo siddik college of engineering located": "The college is located at Byculla, Mumbai, Maharashtra.",

    "which courses are offered in engineering": "The college offers Engineering courses at Diploma and B.E. (Bachelor of Engineering) level only.",

    "which be courses are offered": "The B.E. courses offered include Computer Engineering, Information Technology, Artificial Intelligence and Data Science, and Electronics and Telecommunication Engineering.",

    "which diploma courses are offered": "The Diploma courses offered include Computer Engineering, Information Technology, and Electronics Engineering.",

    "what is the duration of be course": "The duration of the B.E. course is 4 years as per Mumbai University norms.",

    "what is the duration of diploma course": "The duration of the Diploma course is 3 years as per MSBTE norms.",

    "what is the eligibility criteria for be admission": "For B.E. admission, candidates must have passed 10+2 with Physics and Mathematics along with Chemistry or related subjects as per Mumbai University and state government rules.",

    "what is the eligibility criteria for diploma admission": "For Diploma admission, candidates must have passed 10th standard with required subjects as per MSBTE and state government norms.",

    "is admission through cap round": "Yes, admission is done through Centralized Admission Process (CAP) conducted by the State Government.",

    "is jee required for be admission": "Yes, for B.E. admission candidates must appear for JEE Main or other applicable entrance exams as per government rules.",

    "is the college approved by aicte": "Yes, M. H. Saboo Siddik College of Engineering is approved by AICTE.",

    "what documents are required for be admission": "Required documents include 10th and 12th mark sheets, leaving certificate, domicile certificate, caste certificate (if applicable), income certificate, and entrance exam scorecard.",

    "what documents are required for diploma admission": "Required documents include 10th mark sheet, school leaving certificate, caste certificate (if applicable), domicile certificate, and income certificate.",

    "does the college provide hostel facility": "Hostel facilities are subject to availability. Students should contact the college administration for details.",

    "is the college a minority institution": "Yes, M. H. Saboo Siddik College of Engineering is a minority institution.",

    "what is the medium of instruction": "The medium of instruction for all courses is English.",

    "does the college provide placement assistance": "Yes, the college provides placement assistance and career guidance to students.",

    "what is the admission process": "The admission process includes online registration, CAP rounds, document verification, and final admission confirmation.",

    "is lateral entry available": "Yes, lateral entry admission is available for eligible Diploma students as per Mumbai University norms.",

    "does the college have laboratories": "Yes, the college has well-equipped laboratories for all engineering departments.",

    "does the college have library facility": "Yes, the college has a central library with academic books, journals, and digital resources.",

    "what is the academic calendar followed": "The academic calendar is followed as per the University of Mumbai guidelines.",

    "are scholarships available": "Yes, scholarships are available as per government and minority schemes for eligible students.",

    "how can i contact the college": "You can contact the college through its official website or by visiting the campus during working hours.",
    
    "hi": "Hello! I am here to help you with admission related queries, not casual chatting.",

    "hello": "Hi there! Please ask an admission related question.",

    "hey": "Hey! I assist only with admission related information.",

    "how are you": "I am doing fine, but more importantly I am here to help you with admission queries.",

    "what's up": "Nothing much, just answering admission related questions all day.",

    "good morning": "Good morning! Please proceed with your admission related question.",

    "good afternoon": "Good afternoon! I am ready to assist you with admission queries.",

    "good evening": "Good evening! Ask me anything related to admissions.",

    "who are you": "I am an Admission Query Chatbot designed to answer questions about engineering admissions.",

    "what is the name of the college": "The name of the college is M. H. Saboo Siddik College of Engineering.",

    "which university is the college affiliated to": "The college is affiliated to the University of Mumbai.",

    "where is the college located": "M. H. Saboo Siddik College of Engineering is located at Byculla, Mumbai.",

    "is the college government or private": "The college is a private, minority institution affiliated with the University of Mumbai.",

    "is the college approved by aicte": "Yes, the college is approved by AICTE.",

    "which courses are offered": "The college offers Engineering courses at Diploma and B.E. level only.",

    "which be courses are offered": "B.E. courses include Computer Engineering, Information Technology, Artificial Intelligence and Data Science, and Electronics and Telecommunication Engineering.",

    "which diploma courses are offered": "Diploma courses include Computer Engineering, Information Technology, and Electronics Engineering.",

    "is mechanical engineering available": "No, Mechanical Engineering is not offered at this college.",

    "is civil engineering available": "No, Civil Engineering is not offered at this college.",

    "what is the duration of be": "The duration of the B.E. course is 4 years.",

    "what is the duration of diploma": "The duration of the Diploma course is 3 years.",

    "is the syllabus as per mumbai university": "Yes, the syllabus is strictly followed as per University of Mumbai guidelines.",

    "what is the eligibility for be admission": "Candidates must have passed 10+2 with Physics and Mathematics along with Chemistry or related subjects as per Mumbai University norms.",

    "what is the eligibility for diploma admission": "Candidates must have passed 10th standard with required subjects as per MSBTE norms.",

    "is jee compulsory for be admission": "Yes, JEE Main or other applicable entrance exams are required as per government rules.",

    "is admission through cap round": "Yes, admission is done through Centralized Admission Process conducted by the state government.",

    "is lateral entry available": "Yes, lateral entry is available for eligible Diploma students as per Mumbai University rules.",

    "what documents are required for be admission": "Documents required include 10th and 12th mark sheets, leaving certificate, domicile certificate, caste certificate if applicable, income certificate, and entrance exam scorecard.",

    "what documents are required for diploma admission": "Documents required include 10th mark sheet, leaving certificate, domicile certificate, caste certificate if applicable, and income certificate.",

    "is caste certificate required": "Caste certificate is required only for candidates applying under reserved categories.",

    "what is the fee structure": "The fee structure varies by course and category. Candidates should refer to the official admission notification.",

    "are scholarships available": "Yes, government and minority scholarships are available for eligible students.",

    "is minority scholarship available": "Yes, minority scholarships are available for eligible students as per government norms.",

    "does the college have hostel facility": "Hostel facilities are subject to availability. Students should contact the college administration.",

    "does the college have library": "Yes, the college has a central library with academic and reference books.",

    "does the college have laboratories": "Yes, well-equipped laboratories are available for all engineering departments.",

    "does the college provide placements": "Yes, the college provides placement assistance and career guidance.",

    "is attendance compulsory": "Yes, attendance is compulsory as per University of Mumbai rules.",

    "is the medium of instruction english": "Yes, the medium of instruction is English.",

    "how can i contact the college": "You can contact the college through its official website or visit the campus during working hours.",

    "can i visit the college for enquiry": "Yes, you may visit the college campus during working hours for admission enquiries.",

    "thank you":  "You're welcome! Feel free to ask more admission related questions."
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

    # Exact match
    if user_message in qa_database:
        return qa_database[user_message]

    # Keyword-based matching
    user_words = set(user_message.split())
    best_match = None
    highest_score = 0

    for question, answer in qa_database.items():
        question_words = set(clean_text(question).split())
        score = len(user_words & question_words)

        if score > highest_score:
            highest_score = score
            best_match = answer

    if highest_score >= 2:
        return best_match

    return "I am here to help you with admission related queries. Please ask a relevant question."
    

# ============================
# 🔹 HOME ROUTE
# ============================
@app.route("/")
def home():
    return render_template_string("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MHSSCE Admission Bot 🚀</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Poppins', sans-serif;
            background: linear-gradient(-45deg, #ee7752, #e73c7e, #23a6d5, #23d5ab);
            background-size: 400% 400%;
            animation: gradientShift 15s ease infinite;
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
            overflow-x: hidden;
        }

        @keyframes gradientShift {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        .floating-shapes {
            position: fixed;
            width: 100%;
            height: 100%;
            top: 0;
            left: 0;
            pointer-events: none;
            z-index: 0;
        }

        .shape {
            position: absolute;
            opacity: 0.1;
            animation: float 20s infinite ease-in-out;
        }

        .shape:nth-child(1) {
            top: 10%;
            left: 10%;
            width: 80px;
            height: 80px;
            background: white;
            border-radius: 50%;
            animation-delay: 0s;
        }

        .shape:nth-child(2) {
            top: 60%;
            right: 10%;
            width: 120px;
            height: 120px;
            background: white;
            border-radius: 30% 70% 70% 30% / 30% 30% 70% 70%;
            animation-delay: 2s;
        }

        .shape:nth-child(3) {
            bottom: 10%;
            left: 20%;
            width: 60px;
            height: 60px;
            background: white;
            transform: rotate(45deg);
            animation-delay: 4s;
        }

        @keyframes float {
            0%, 100% { transform: translateY(0) rotate(0deg); }
            50% { transform: translateY(-50px) rotate(180deg); }
        }

        .container {
            max-width: 1100px;
            width: 100%;
            display: flex;
            gap: 25px;
            flex-wrap: wrap;
            position: relative;
            z-index: 1;
        }

        .info-panel {
            flex: 1;
            min-width: 280px;
            background: rgba(255, 255, 255, 0.15);
            backdrop-filter: blur(20px);
            border-radius: 25px;
            padding: 30px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
            border: 1px solid rgba(255, 255, 255, 0.3);
            animation: slideInLeft 0.8s ease-out;
            transition: transform 0.3s ease;
        }

        .info-panel:hover {
            transform: translateY(-5px);
        }

        @keyframes slideInLeft {
            from {
                opacity: 0;
                transform: translateX(-50px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }

        .info-panel h2 {
            color: white;
            margin-bottom: 15px;
            font-size: 1.8em;
            font-weight: 700;
            text-shadow: 2px 2px 10px rgba(0, 0, 0, 0.3);
        }

        .college-badge {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 15px;
            border-radius: 15px;
            margin-bottom: 20px;
            animation: pulse 2s infinite;
        }

        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.02); }
        }

        .college-badge p {
            color: white;
            margin: 5px 0;
            font-weight: 500;
        }

        .info-panel h3 {
            color: white;
            margin-top: 25px;
            margin-bottom: 15px;
            font-size: 1.2em;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .info-panel ul {
            list-style: none;
            padding-left: 0;
        }

        .info-panel li {
            padding: 12px 15px;
            color: white;
            background: rgba(255, 255, 255, 0.1);
            margin-bottom: 8px;
            border-radius: 10px;
            transition: all 0.3s ease;
            cursor: default;
        }

        .info-panel li:hover {
            background: rgba(255, 255, 255, 0.25);
            transform: translateX(5px);
        }

        .info-panel li:before {
            content: "✨ ";
            margin-right: 8px;
        }

        .chatbox {
            flex: 1.5;
            min-width: 320px;
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(20px);
            border-radius: 25px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
            overflow: hidden;
            display: flex;
            flex-direction: column;
            max-height: 650px;
            animation: slideInRight 0.8s ease-out;
            border: 2px solid rgba(255, 255, 255, 0.5);
        }

        @keyframes slideInRight {
            from {
                opacity: 0;
                transform: translateX(50px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }

        .chat-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 25px;
            text-align: center;
            position: relative;
            overflow: hidden;
        }

        .chat-header::before {
            content: '';
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: linear-gradient(45deg, transparent, rgba(255, 255, 255, 0.1), transparent);
            animation: shine 3s infinite;
        }

        @keyframes shine {
            0% { transform: translateX(-100%) translateY(-100%) rotate(45deg); }
            100% { transform: translateX(100%) translateY(100%) rotate(45deg); }
        }

        .chat-header h1 {
            font-size: 1.6em;
            margin-bottom: 8px;
            font-weight: 700;
            position: relative;
            z-index: 1;
        }

        .chat-header p {
            font-size: 0.95em;
            opacity: 0.95;
            position: relative;
            z-index: 1;
        }

        .status-badge {
            display: inline-block;
            padding: 5px 15px;
            background: rgba(255, 255, 255, 0.2);
            border-radius: 20px;
            margin-top: 10px;
            font-size: 0.85em;
        }

        .status-dot {
            display: inline-block;
            width: 8px;
            height: 8px;
            background: #4ade80;
            border-radius: 50%;
            margin-right: 5px;
            animation: blink 1.5s infinite;
        }

        @keyframes blink {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.3; }
        }

        .chatlog {
            flex: 1;
            overflow-y: auto;
            padding: 25px;
            background: linear-gradient(to bottom, #f8f9ff 0%, #ffffff 100%);
        }

        .message {
            margin-bottom: 20px;
            animation: messageSlide 0.4s ease-out;
        }

        @keyframes messageSlide {
            from { 
                opacity: 0; 
                transform: translateY(20px) scale(0.95); 
            }
            to { 
                opacity: 1; 
                transform: translateY(0) scale(1); 
            }
        }

        .user-message {
            display: flex;
            justify-content: flex-end;
        }

        .user-message .bubble {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 14px 20px;
            border-radius: 20px 20px 5px 20px;
            max-width: 75%;
            word-wrap: break-word;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
            position: relative;
            animation: bubblePop 0.3s ease-out;
        }

        @keyframes bubblePop {
            0% { transform: scale(0.8); }
            50% { transform: scale(1.05); }
            100% { transform: scale(1); }
        }

        .bot-message {
            display: flex;
            justify-content: flex-start;
        }

        .bot-message .bubble {
            background: white;
            color: #333;
            padding: 14px 20px;
            border-radius: 20px 20px 20px 5px;
            max-width: 75%;
            word-wrap: break-word;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
            border: 2px solid #f0f0f0;
            position: relative;
            animation: bubblePop 0.3s ease-out;
        }

        .bot-message .bubble::before {
            content: '🤖';
            position: absolute;
            left: -35px;
            top: 50%;
            transform: translateY(-50%);
            font-size: 1.5em;
            animation: robotBounce 1s infinite;
        }

        @keyframes robotBounce {
            0%, 100% { transform: translateY(-50%); }
            50% { transform: translateY(-55px); }
        }

        .input-area {
            display: flex;
            padding: 20px;
            background: white;
            border-top: 2px solid #f0f0f0;
            gap: 12px;
        }

        #userInput {
            flex: 1;
            padding: 15px 22px;
            border: 2px solid #e0e0e0;
            border-radius: 30px;
            font-size: 1em;
            outline: none;
            transition: all 0.3s ease;
            font-family: 'Poppins', sans-serif;
        }

        #userInput:focus {
            border-color: #667eea;
            box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.1);
            transform: translateY(-2px);
        }

        button {
            padding: 15px 30px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 30px;
            cursor: pointer;
            font-size: 1em;
            font-weight: 600;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
            font-family: 'Poppins', sans-serif;
        }

        button:hover {
            transform: translateY(-3px);
            box-shadow: 0 6px 25px rgba(102, 126, 234, 0.6);
        }

        button:active {
            transform: translateY(-1px);
        }

        .typing-indicator {
            display: none;
            padding: 15px 25px;
            color: #999;
            font-style: italic;
            font-size: 0.9em;
        }

        .typing-indicator.active {
            display: flex;
            align-items: center;
            gap: 8px;
            animation: fadeIn 0.3s ease;
        }

        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }

        .typing-dots {
            display: flex;
            gap: 4px;
        }

        .typing-dots span {
            width: 8px;
            height: 8px;
            background: #667eea;
            border-radius: 50%;
            animation: typingBounce 1.4s infinite ease-in-out;
        }

        .typing-dots span:nth-child(2) { animation-delay: 0.2s; }
        .typing-dots span:nth-child(3) { animation-delay: 0.4s; }

        @keyframes typingBounce {
            0%, 60%, 100% { transform: translateY(0); }
            30% { transform: translateY(-10px); }
        }

        .chatlog::-webkit-scrollbar {
            width: 10px;
        }

        .chatlog::-webkit-scrollbar-track {
            background: #f1f1f1;
            border-radius: 10px;
        }

        .chatlog::-webkit-scrollbar-thumb {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 10px;
        }

        .chatlog::-webkit-scrollbar-thumb:hover {
            background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
        }

        @media (max-width: 768px) {
            .container {
                flex-direction: column;
            }
            
            .info-panel {
                order: 2;
            }
            
            .chatbox {
                order: 1;
                max-height: 550px;
            }

            .bot-message .bubble::before {
                left: -30px;
                font-size: 1.2em;
            }
        }

        .quick-questions {
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
            padding: 15px 25px;
            background: #f8f9ff;
            border-top: 2px solid #f0f0f0;
        }

        .quick-btn {
            padding: 8px 16px;
            background: white;
            border: 2px solid #667eea;
            color: #667eea;
            border-radius: 20px;
            cursor: pointer;
            font-size: 0.85em;
            transition: all 0.3s ease;
            font-family: 'Poppins', sans-serif;
            font-weight: 500;
        }

        .quick-btn:hover {
            background: #667eea;
            color: white;
            transform: translateY(-2px);
        }
    </style>
</head>
<body>

<div class="floating-shapes">
    <div class="shape"></div>
    <div class="shape"></div>
    <div class="shape"></div>
</div>

<div class="container">
    <div class="info-panel">
        <h2>🎓 College Info</h2>
        <div class="college-badge">
            <p><strong>M.H. Saboo Siddik College</strong></p>
            <p>📍 Byculla, Mumbai</p>
            <p>🏛️ Mumbai University</p>
            <p>✅ AICTE Approved</p>
        </div>

        <h3>💻 B.E. Courses (4 Years)</h3>
        <ul>
            <li>Computer Engineering</li>
            <li>Information Technology</li>
            <li>AI & Data Science</li>
            <li>Electronics & Telecom</li>
        </ul>

        <h3>🎯 Diploma Courses (3 Years)</h3>
        <ul>
            <li>Computer Engineering</li>
            <li>Information Technology</li>
            <li>Electronics Engineering</li>
        </ul>

        <h3>⚡ Quick Facts</h3>
        <ul>
            <li>CAP Round Admissions</li>
            <li>JEE Required for B.E.</li>
            <li>Scholarships Available</li>
            <li>100% Placement Support</li>
        </ul>
    </div>

    <div class="chatbox">
        <div class="chat-header">
            <h1>🚀 Admission Bot</h1>
            <p>Your 24/7 admission buddy!</p>
            <div class="status-badge">
                <span class="status-dot"></span>Online Now
            </div>
        </div>
        
        <div class="chatlog" id="chatlog">
            <div class="message bot-message">
                <div class="bubble">
                    Hey there! 👋 Welcome to MHSSCE! I'm your admission bot and I'm here to help you with everything about courses, eligibility, documents, and more. Fire away your questions! 🎯
                </div>
            </div>
        </div>

        <div class="quick-questions">
            <button class="quick-btn" onclick="askQuestion('Which courses are offered?')">📚 Courses</button>
            <button class="quick-btn" onclick="askQuestion('What is the eligibility for BE?')">📝 Eligibility</button>
            <button class="quick-btn" onclick="askQuestion('What documents are required?')">📄 Documents</button>
        </div>

        <div class="typing-indicator" id="typingIndicator">
            <div class="typing-dots">
                <span></span>
                <span></span>
                <span></span>
            </div>
            Bot is typing...
        </div>
        
        <div class="input-area">
            <input 
                type="text" 
                id="userInput" 
                placeholder="Ask me anything..." 
                onkeypress="handleKeyPress(event)"
            />
            <button onclick="sendMessage()">Send 🚀</button>
        </div>
    </div>
</div>

<script>
    const API_URL = 'http://127.0.0.1:5000/get';

    function handleKeyPress(event) {
        if (event.key === 'Enter') {
            sendMessage();
        }
    }

    function askQuestion(question) {
        document.getElementById('userInput').value = question;
        sendMessage();
    }

    async function sendMessage() {
        const input = document.getElementById("userInput");
        const message = input.value.trim();
        
        if (message === "") return;

        const chatlog = document.getElementById("chatlog");
        
        const userDiv = document.createElement("div");
        userDiv.className = "message user-message";
        userDiv.innerHTML = `<div class="bubble">${escapeHtml(message)}</div>`;
        chatlog.appendChild(userDiv);
        
        input.value = "";
        chatlog.scrollTop = chatlog.scrollHeight;

        const typingIndicator = document.getElementById("typingIndicator");
        typingIndicator.classList.add("active");

        try {
            const response = await fetch(API_URL, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ msg: message })
            });

            const data = await response.json();
            
            setTimeout(() => {
                typingIndicator.classList.remove("active");
                
                const botDiv = document.createElement("div");
                botDiv.className = "message bot-message";
                botDiv.innerHTML = `<div class="bubble">${escapeHtml(data.reply)}</div>`;
                chatlog.appendChild(botDiv);
                
                chatlog.scrollTop = chatlog.scrollHeight;
            }, 800);
        } catch (error) {
            typingIndicator.classList.remove("active");
            
            const errorDiv = document.createElement("div");
            errorDiv.className = "message bot-message";
            errorDiv.innerHTML = `<div class="bubble">⚠️ Oops! Server seems offline. Try again in a bit! 🔄</div>`;
            chatlog.appendChild(errorDiv);
            
            chatlog.scrollTop = chatlog.scrollHeight;
        }
    }

    function escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    document.getElementById("userInput").focus();
</script>

</body>
</html>
""")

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
