class Course:
    def __init__(self, title, description, instructor, duration, topics=None, rating=None):
        self.title = title
        self.description = description
        self.instructor = instructor
        self.duration = duration
        self.topics = topics if topics is not None else []
        self.rating = rating

    def __repr__(self):
        return f"<Course {self.title} by {self.instructor}>"

def rating_to_stars(rating):
    """Convert a 0-5 rating into (filled, empty) whole-star counts, clamped to range.

    Uses round-half-up (not Python's banker's rounding) so .5 ratings round
    consistently, e.g. 3.5 -> 4 and 4.5 -> 5.
    """
    if rating is None:
        return None
    clamped = max(0, min(5, rating))
    filled = min(5, int(clamped + 0.5))
    return filled, 5 - filled

courses = [
    Course("Introduction to Python", "Learn the basics of Python programming.", "John Doe", "4 weeks",
           ["Variables and Data Types", "Control Structures", "Functions", "Object-Oriented Programming"], rating=4.5),
    Course("Web Development with Flask", "Build web applications using Flask.", "Jane Smith", "6 weeks",
           ["Flask Basics", "Routing and Templates", "Forms and Validation", "Database Integration", "Deployment"], rating=4.0),
    Course("Data Science Fundamentals", "An introduction to data science concepts and tools.", "Alice Johnson", "8 weeks",
           ["Statistics Basics", "Python for Data Science", "Data Visualization", "Machine Learning Introduction"], rating=3.5),
    Course("Go Programming Essentials", "Master Go programming language from basics to advanced concepts.", "Robert Chen", "5 weeks",
           ["Go Basics and Syntax", "Goroutines and Concurrency", "Channels and Synchronization", "Web Services with Go", "Testing and Deployment"], rating=5.0),
]

class Video:
    def __init__(self, title, description, youtube_id, duration):
        self.title = title
        self.description = description
        self.youtube_id = youtube_id
        self.duration = duration

    def __repr__(self):
        return f"<Video {self.title} ({self.youtube_id})>"

videos = [
    Video("Python Crash Course", "A fast-paced introduction to Python syntax and core concepts.", "rfscVS0vtbw", "1h 40m"),
    Video("Flask in 15 Minutes", "Get a Flask app up and running quickly with routes and templates.", "Z1RJmh_OqeA", "15m"),
    Video("Data Science Overview", "A tour of the tools and workflow used in modern data science.", "ua-CiDNNj30", "45m"),
    Video("Understanding Goroutines", "A deep dive into Go's concurrency model with goroutines and channels.", "LvgVSSpwND8", "30m"),
]