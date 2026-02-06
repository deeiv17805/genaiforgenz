from flask import Flask, render_template, request, session
from nlp_utils import summarize, extract_skills
from roadmap import analyze_profile

app = Flask(__name__)
app.secret_key = "career-chatbot-secret"

@app.route("/", methods=["GET", "POST"])
def chat():
    if "stage" not in session:
        session["stage"] = "job"

    bot_reply = ""

    if request.method == "POST":
        user_input = request.form["message"]

        if session["stage"] == "job":
            session["job_desc"] = user_input
            session["stage"] = "resume"
            bot_reply = "Got it 👍 Now paste your resume text."

        elif session["stage"] == "resume":
            job_desc = session["job_desc"]
            resume_text = user_input

            summary = summarize(job_desc)
            skills = extract_skills(job_desc)
            present, missing, roadmap = analyze_profile(job_desc, resume_text, skills)

            bot_reply = f"""
📌 Job Summary:
{summary}

✅ Skills you already have:
{', '.join(present) if present else 'None detected'}

❌ Skills to improve:
{', '.join(missing)}

🧭 Personalized Learning Roadmap:
"""

            for skill, steps in roadmap.items():
                bot_reply += f"\n🔹 {skill.upper()}:\n"
                for step in steps:
                    bot_reply += f"• {step}\n"

            session.clear()

    return render_template("chat.html", bot_reply=bot_reply)

if __name__ == "__main__":
    app.run(debug=True)
