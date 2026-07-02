from flask import Flask, render_template
from views import index, course, contact, videos_view
from models import rating_to_stars

app = Flask(__name__)
app.jinja_env.globals['rating_to_stars'] = rating_to_stars

app.add_url_rule('/', endpoint='index', view_func=index)
app.add_url_rule('/course/<course_id>', endpoint='course', view_func=course)
app.add_url_rule('/contact', endpoint='contact', view_func=contact, methods=['GET', 'POST'])
app.add_url_rule('/videos', endpoint='videos', view_func=videos_view)

if __name__ == '__main__':
    app.run(debug=True)