from flask import Flask, render_template
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length, Email
from flask import flash, redirect, url_for
from model import *
app = Flask(__name__)
app.config.from_pyfile('config.py')
db.init_app(app)

from form import *


@app.route('/')
@app.route('/', methods=['GET', 'POST'])
def hello():
    form = ContactForm()

    if form.validate_on_submit():
        new_msg = ContactMessage(
            name=form.name.data,
            email=form.email.data,
            message=form.message.data
        )
        db.session.add(new_msg)
        db.session.commit()

        flash(f'Thank you {form.name.data}! We got your message 😊', 'success')
        return redirect(url_for('hello'))

    return render_template("index.html", form=form)


with app.app_context():
    db.create_all()
@app.route('/user')
def user_admin():
    return render_template("user.html" )

if __name__ == '__main__':
    app.run(debug=True)


