import os
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv

load_dotenv()
from flask import Flask, render_template

app = Flask(__name__)

# Edit this section to update your details.
PROFILE = {
    "name": "Mitchel James Solano",
    "role": "Backend Engineer | Python, JavaScript and Automation",
    "about": "Developer with experience in automation, macro-based tools and full-stack applications, "
             "plus a background in quality assurance and technical support. Certified Lean Six Sigma "
             "Yellow Belt, looking for a Backend Engineer role designing scalable systems.",
    "location": "Quezon City, Philippines",
    "email": "mitano1985@gmail.com",
    "github": "",  # add your GitHub URL to show the link
    "skills": ["Python", "JavaScript", "Visual Basic / VB.Net", "C++", "Backend web development",
               "Front-end web development", "Automation Anywhere", "Access databases (mdb/accdb)",
               "Agile", "Lean Six Sigma", "NICE/RTPO systems", "MS Office", "PC troubleshooting"],
    # Add entries like {"title": "", "description": "", "tech": "", "link": ""}
    "projects": [],
    "experience": [
        ("Data Custodian (dual role)", "Sagility Health Inc.", "February 2026 to present",
         "Store, secure and maintain organizational data, and use it to identify issues and help meet client needs."),
        ("Senior Developer (dual role)", "Hinduja Global Solutions / Sagility Health Inc.", "November 2022 to present",
         "Design and maintain macro-based front-end forms used by Operations and other departments for data entry, graphs, automation and backend data storage."),
        ("RPA Developer", "Hinduja Global Solutions", "February 2018 to October 2022",
         "Built full-stack automation tools in VB.Net and Access using Agile, to address client documentation errors. Automated data entry in JavaScript-based legacy systems to record insurance claim updates."),
        ("COB QA Specialist", "Hinduja Global Solutions", "July 2014 to February 2018",
         "Audited and aligned processes for Coordination of Benefits specialists handling calls for US clients."),
        ("COB Specialist", "Hinduja Global Solutions", "November 2012 to July 2014",
         "Coordinated medical benefits for US health insurers."),
        ("Technical Support Representative 2", "Convergys Philippines Services Corp.", "February 2012 to July 2012",
         "Troubleshot AT&T internet connections for North American customers by phone."),
        ("Field Service Engineer", "Ubix Corporation", "September 2009 to March 2011",
         "Troubleshot and maintained photocopiers in the field."),
        ("Technical Support Representative", "Etelecare Global Solutions Inc.", "December 2008 to June 2009",
         "Troubleshot Dell computers for North American customers by phone."),
    ],
    "certifications": [
        "The Complete Claude Code & Claude Cowork Masterclass (December 2026)",
        "IBM Full-Stack JavaScript Developer, Coursera (November 2026)",
        "Microsoft Python Development, Coursera (September 2026)",
        "Lean Six Sigma Yellow Belt, Process Doctors Academy",
        "100 Days of Code: The Complete Python Pro Bootcamp, Udemy",
        "100 Days of Code Web Development Bootcamp, Udemy",
        "The Complete Full-Stack Web Development Bootcamp, Udemy",
        "Automation Anywhere Training",
    ],
    "education": "BS Electronics and Communications Engineering, Aquinas University of Legazpi (2002 to 2008)",
}


@app.route("/")
def home():
    now = datetime.now(timezone(timedelta(hours=8)))  # Philippine time
    return render_template(
        "index.html", p=PROFILE, now=now.strftime("%B %d, %Y, %I:%M %p")
    )

if __name__ == "__main__":
    app.run(debug=True)