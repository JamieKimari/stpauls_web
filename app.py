import os
from flask import Flask, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-change-this-in-production")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")
SLIDESHOW_DIR = os.path.join(STATIC_DIR, "slideshow")
IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png", ".gif", ".webp")

SCHOOL_DETAILS = {
    "name": "St Paul's Boys' Senior School, Gathuki-ini",
    "motto": "MOULD THE FUTURE",
    "tagline": "Mould the Mind. Shape the Character. Transform the Future.",
    "description": (
        "A centre of academic excellence, discipline and character development "
        "where young men are prepared to mould the future."
    ),
    "phone": "0722321513 / 0721118572",
    "category": "Public_Cluster C3",
    "email": "stpaulsboyz@gmail.com",
    "address": "73-10200, Murang'a",
    "location": "17km from Murang'a town, off Murang'a-Kiriaini Road",
    "vision": "Become a competitive school whose achievements will be envied by the nation at large.",
    "mission": (
        "To provide quality education that will mould the character of the youth "
        "through discipline and hardwork so that they acquire intellectual, moral, "
        "spiritual and social standards for a better and productive future."
    ),
}


def has_logo() -> bool:
    return os.path.isfile(os.path.join(STATIC_DIR, "school_logo.png"))


def get_slideshow_images() -> list[str]:
    if not os.path.isdir(SLIDESHOW_DIR):
        return []
    files = [
        f
        for f in os.listdir(SLIDESHOW_DIR)
        if os.path.isfile(os.path.join(SLIDESHOW_DIR, f))
        and f.lower().endswith(IMAGE_EXTENSIONS)
    ]
    files.sort()
    return [f"slideshow/{filename}" for filename in files]


@app.context_processor
def inject_globals():
    return {
        "school": SCHOOL_DETAILS,
        "has_logo": has_logo(),
    }


@app.route("/")
def home():
    slides = get_slideshow_images()
    features = [
        ("ACADEMICS", "Quality education and experienced teachers", url_for("academics")),
        ("ADMISSIONS", "Join our school and mould your future", url_for("admissions")),
        ("STUDENT LIFE", "Sports, clubs, leadership and activities", url_for("student_life")),
        ("FACILITIES", "Modern learning and school facilities", url_for("gallery")),
    ]
    return render_template("home.html", active="home", slides=slides, features=features)


@app.route("/about")
def about():
    return render_template("about.html", active="about")


@app.route("/academics")
def academics():
    subjects = [
          #("CBE PATHWAYS", "1.STEM (a.Pure Sciences(Biology,Chemistry,Physics,General Science,Mathematics), b.Applied Sciences(Agriculture, Computer Studies, Home Science), c. Technical Studies(Electricity,Building&Construction,Metalwork,Power Mechanics,Woodwork)). 2.SOCIAL SCIENCES (a. Languages & Literature (Literature in English,Fasihi ya Kiswahili,Sign Language,Mandarin Chinese), b) Humanities & Business Studies(Christian Religious Education (CRE),Business Studies,History and Citizenship,Geography)). 3.ARTS & SPORTS SCIENCE (Sports science, Arts) ."),
        ("MATHEMATICS", "Developing logical thinking, problem solving and numerical skills."),
        ("SCIENCES", "Building scientific knowledge through theory and practical learning."),
        ("LANGUAGES", "Developing communication, reading, writing and presentation skills."),
        ("HUMANITIES", "Understanding society, history, geography and responsible citizenship."),
        ("ICT", "Developing digital literacy and modern technology skills."),
        ("TECHNICAL SUBJECTS", "Encouraging practical skills, creativity and innovation."),
       
    ]
    return render_template("academics.html", active="academics", subjects=subjects)


@app.route("/admissions")
def admissions():
    steps = [
        "Contact the school administration.",
        "Obtain the relevant admission information.",
        "Complete the required forms.",
        "Submit the required documentation.",
        "Follow the instructions provided by the school.",
    ]
    return render_template("admissions.html", active="admissions", steps=steps)


@app.route("/student-life")
def student_life():
    activities = [
        ("SPORTS", "Football, athletics and other sporting activities."),
        ("CLUBS", "Academic, creative and interest-based student clubs which include: President's Award, Scouts, St. John's Ambulance, Journalism, Wildlife, Chinese Club, Science and engeneering, Peace Club."),
        ("LEADERSHIP", "Opportunities for students to develop leadership and responsibility."),
        ("MUSIC & TALENT", "Opportunities to develop creative and performing talents."),
        ("DEBATE", "Developing communication, confidence and critical thinking."),
        ("COMMUNITY", "Encouraging teamwork, service and responsible citizenship."),
    ]
    return render_template("student_life.html", active="student_life", activities=activities)


@app.route("/news")
def news():
    events = [
        ("ACADEMIC ACTIVITIES", "School academic activities, examinations and educational programmes."),
        ("SPORTS EVENTS", "Inter-school competitions, sports days and other sporting activities."),
        ("SCHOOL EVENTS", "Important school functions, meetings and student activities."),
        ("PARENT ACTIVITIES", "Information and activities involving parents and guardians."),
    ]
    return render_template("news.html", active="news", events=events)


@app.route("/gallery")
def gallery():
    photos = get_slideshow_images()
    return render_template("gallery.html", active="gallery", photos=photos)


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        sender_name = request.form.get("name", "").strip()
        sender_email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()
        if not sender_name or not message:
            flash("Please enter your name and message before submitting.", "error")
        else:
            flash(
                f"Thank you, {sender_name}. Your inquiry has been noted for {SCHOOL_DETAILS['name']}.",
                "success",
            )
            return redirect(url_for("contact"))
    return render_template("contact.html", active="contact")


@app.route("/school-info")
def school_info():
    return render_template("school_info.html", active="school_info")


if __name__ == "__main__":
    app.run(debug=True, port=5000)