from flask import Flask, render_template, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length

app = Flask(__name__)

app.config['SECRET_KEY'] = 'dev-secret-change-in-protection'

RECORDS = []

class RecordForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired(message='Title is required'), Length(min=1, max=140, message='Title must be 1-140 characters')])

    content = TextAreaField('Content', validators=[Length(max=2000, message='Content cannot exceed 2000 characters')])

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/records")
def list_records():
    return render_template('records_list.html')

if __name__ == "__main__":
    app.run(debug=True)