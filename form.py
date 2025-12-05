from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired

# @app.route('/', methods=['GET', 'POST'])
# def form_field():
#     form = MyForm()
#
#     if form.validate_on_submit():  # Checks if the form was submitted and is valid
#         flash(f'Form submitted with name: {form.name.data}')
#         return redirect(url_for('index'))
#
#     return render_template('index.html', form=form)

class ContactForm(FlaskForm):
    name = StringField('name', validators=[DataRequired()])
    email= StringField('email', validators=[DataRequired()])
    message = StringField('message', validators=[DataRequired()])
    submit = SubmitField('Submit')
