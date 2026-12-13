print("SERVER STARTING...")

from flask import Flask, render_template, request
import pdfplumber
import os
from flask import Flask
from flask import render_template
from flask import request

import pdfplumber
import os

app = Flask(__name__)

UPLOAD_DIR = "uploads"

SKILL_DATABASE = [

    "python",
    "sql",
    "excel",
    "power bi",
    "machine learning",
    "deep learning",
    "nlp",
    "statistics",
    "tensorflow",
    "pytorch",
    "html",
    "css",
    "javascript",
    "react",
    "java",
    "c++"
]

ROLE_REQUIREMENTS = {

    "data scientist":[
        "python",
        "machine learning",
        "statistics",
        "sql",
        "deep learning",
        "nlp"
    ],

    "data analyst":[
        "sql",
        "excel",
        "power bi",
        "statistics",
        "python"
    ],

    "web developer":[
        "html",
        "css",
        "javascript",
        "react"
    ]

}

@app.route("/")
def home():

    return render_template(
        "dashboard.html"
    )

@app.route("/evaluate", methods=["POST"])
def evaluate():

    file = request.files["resume"]

    role = request.form["role"].lower()

    path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    file.save(path)

    resume_text = ""

    with pdfplumber.open(path) as pdf:

        for page in pdf.pages:

            text = page.extract_text()

            if text:
                resume_text += text.lower()

    extracted_skills = []

    for skill in SKILL_DATABASE:

        if skill in resume_text:
            extracted_skills.append(skill)

    required_skills = ROLE_REQUIREMENTS.get(
        role,
        []
    )

    matched = []

    missing = []

    for skill in required_skills:

        if skill in extracted_skills:
            matched.append(skill)
        else:
            missing.append(skill)

    score = 0

    if len(required_skills) > 0:

        score = int(
            len(matched)
            /
            len(required_skills)
            * 100
        )

    output = f"""
    <h2>Analysis Complete ✅</h2>

    <p>
    <strong>Target Role:</strong>
    {role}
    </p>

    <p>
    <strong>Resume Score:</strong>
    {score}/100
    </p>

    <h3>Detected Skills</h3>

    <ul>
    {''.join([f'<li>{s}</li>' for s in extracted_skills])}
    </ul>

    <h3>Matched Skills</h3>

    <ul>
    {''.join([f'<li>{s}</li>' for s in matched])}
    </ul>

    <h3>Missing Skills</h3>

    <ul>
    {''.join([f'<li>{s}</li>' for s in missing])}
    </ul>

    <h3>Recommended Roadmap</h3>

    <ol>
    {''.join([f'<li>Learn {s}</li>' for s in missing])}
    </ol>

    <hr>

    <h3>Resume Text Preview</h3>

    <pre>
    {resume_text[:2000]}
    </pre>
    """

    return render_template(
        "dashboard.html",
        result=output
    )
if __name__ == "__main__":
    print("RUNNING FLASK...")
    
    if not os.path.exists(UPLOAD_DIR):
        os.makedirs(UPLOAD_DIR)

    app.run(debug=True)