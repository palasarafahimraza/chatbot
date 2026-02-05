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
<html>
<head>
    <title>Admission Query Chatbot</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f4f6f8;
        }
        .chatbox {
            width: 400px;
            margin: 50px auto;
            background: white;
            border-radius: 10px;
            box-shadow: 0 0 10px gray;
            padding: 15px;
        }
        .chatlog {
            height: 300px;
            overflow-y: auto;
            border: 1px solid #ccc;
            padding: 10px;
            margin-bottom: 10px;
        }
        .user {
            text-align: right;
            color: blue;
            margin: 5px;
        }
        .bot {
            text-align: left;
            color: green;
            margin: 5px;
        }
        input {
            width: 75%;
            padding: 8px;
        }
        button {
            width: 20%;
            padding: 8px;
            background: #007BFF;
            color: white;
            border: none;
            cursor: pointer;
        }
    </style>
</head>
<body>

<div class="chatbox">
    <h3>🎓 Admission Query Chatbot</h3>
    <div class="chatlog" id="chatlog"></div>
    <input type="text" id="userInput" placeholder="Ask your question..." />
    <button onclick="sendMessage()">Send</button>
</div>

<script>
function sendMessage() {
    let input = document.getElementById("userInput");
    let message = input.value.trim();
    if (message === "") return;

    let chatlog = document.getElementById("chatlog");
    chatlog.innerHTML += "<div class='user'>You: " + message + "</div>";

    fetch("/get", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({msg: message})
    })
    .then(res => res.json())
    .then(data => {
        chatlog.innerHTML += "<div class='bot'>Bot: " + data.reply + "</div>";
        chatlog.scrollTop = chatlog.scrollHeight;
    });

    input.value = "";
}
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
