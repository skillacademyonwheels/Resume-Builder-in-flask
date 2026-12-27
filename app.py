import os
import re

import pandas as pd
from flask import Flask, render_template, request


app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    resume = None

    if request.method == "POST":
        skills = [skill.strip() for skill in request.form.get("skills", "").split(",") if skill.strip()]
        resume = {
            "name": request.form.get("name", "").strip(),
            "title": request.form.get("title", "").strip(),
            "email": request.form.get("email", "").strip(),
            "phone": request.form.get("phone", "").strip(),
            "address": request.form.get("address", "").strip(),
            "summary": request.form.get("summary", "").strip(),
            "education": request.form.get("education", "").strip(),
            "experience": request.form.get("experience", "").strip(),
            "skills": skills,
        }

        applicant_name = resume["name"] or "applicant"
        safe_name = re.sub(r'[<>:"/\\|?*]', "", applicant_name).strip()
        safe_name = re.sub(r"\s+", "_", safe_name) or "applicant"
        csv_path = os.path.join(app.root_path, f"{safe_name}.csv")
        csv_row = resume.copy()
        csv_row["skills"] = ", ".join(skills)
        pd.DataFrame([csv_row]).to_csv(csv_path, index=False)

    return render_template("index.html", resume=resume)


if __name__ == "__main__":
    app.run(debug=True)