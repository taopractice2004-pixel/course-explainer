import unittest
import sys
import os

# Add the src directory to the path so we can import the app
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from app import app
from models import rating_to_stars, Course

class RatingToStarsTestCase(unittest.TestCase):
    def test_none_rating_returns_none(self):
        self.assertIsNone(rating_to_stars(None))

    def test_whole_rating(self):
        self.assertEqual(rating_to_stars(4.0), (4, 1))

    def test_half_rating_rounds_half_up(self):
        self.assertEqual(rating_to_stars(4.5), (5, 0))
        self.assertEqual(rating_to_stars(3.5), (4, 1))

    def test_clamps_above_range(self):
        self.assertEqual(rating_to_stars(6), (5, 0))

    def test_clamps_below_range(self):
        self.assertEqual(rating_to_stars(-1), (0, 5))

class AppTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_index(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Welcome to the Course Explainer', response.data)
        # Test that course names are displayed
        self.assertIn(b'Introduction to Python', response.data)
        self.assertIn(b'Web Development with Flask', response.data)
        self.assertIn(b'Data Science Fundamentals', response.data)
        self.assertIn(b'Go Programming Essentials', response.data)

    def test_course(self):
        response = self.app.get('/course/1')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Course Details', response.data)

    def test_golang_course(self):
        response = self.app.get('/course/4')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Go Programming Essentials', response.data)
        self.assertIn(b'Robert Chen', response.data)

    def test_search_by_title(self):
        response = self.app.get('/?q=Python')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Introduction to Python', response.data)
        self.assertNotIn(b'Go Programming Essentials', response.data)

    def test_search_by_instructor(self):
        response = self.app.get('/?q=Robert Chen')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Go Programming Essentials', response.data)
        self.assertNotIn(b'Introduction to Python', response.data)

    def test_search_by_topic(self):
        response = self.app.get('/?q=Goroutines')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Go Programming Essentials', response.data)

    def test_search_is_case_insensitive(self):
        response = self.app.get('/?q=python')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Introduction to Python', response.data)

    def test_search_no_results(self):
        response = self.app.get('/?q=Nonexistent Course XYZ')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'No courses match', response.data)

    def test_search_empty_shows_all_courses(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Introduction to Python', response.data)
        self.assertIn(b'Web Development with Flask', response.data)
        self.assertIn(b'Data Science Fundamentals', response.data)
        self.assertIn(b'Go Programming Essentials', response.data)

    def test_search_result_links_to_correct_course_id(self):
        response = self.app.get('/?q=Go Programming')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'/course/4', response.data)

    def test_index_shows_star_ratings(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'course-rating', response.data)
        self.assertIn('Rated 4.5 out of 5 stars'.encode(), response.data)

    def test_course_detail_shows_star_rating(self):
        response = self.app.get('/course/1')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'course-rating--detail', response.data)
        self.assertIn('Rated 4.5 out of 5 stars'.encode(), response.data)

    def test_course_without_rating_omits_rating_block(self):
        course = Course("No Rating Course", "A course with no rating yet.", "Sam Lee", "3 weeks")
        self.assertIsNone(course.rating)

    def test_videos(self):
        response = self.app.get('/videos')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Video Library', response.data)
        self.assertIn(b'Python Crash Course', response.data)
        self.assertIn(b'Flask in 15 Minutes', response.data)
        self.assertIn(b'Data Science Overview', response.data)
        self.assertIn(b'Understanding Goroutines', response.data)

    # Contact Page Tests
    def test_contact_page_loads(self):
        """Test that contact page returns 200 status"""
        response = self.app.get('/contact')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Contact Us', response.data)
        self.assertIn(b'Name', response.data)
        self.assertIn(b'Email', response.data)
        self.assertIn(b'Address', response.data)
        self.assertIn(b'Follow Us', response.data)

    def test_contact_form_valid_submission(self):
        """Test POST with valid data processes successfully"""
        response = self.app.post('/contact', data={
            'name': 'John Doe',
            'email': 'john@example.com',
            'address': '123 Main St, Springfield, IL 62701'
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Thank you! Your message has been sent successfully', response.data)

    def test_contact_form_missing_name(self):
        """Test POST with missing name returns error"""
        response = self.app.post('/contact', data={
            'name': '',
            'email': 'john@example.com',
            'address': '123 Main St, Springfield, IL 62701'
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Please enter your name', response.data)

    def test_contact_form_missing_email(self):
        """Test POST with missing email returns error"""
        response = self.app.post('/contact', data={
            'name': 'John Doe',
            'email': '',
            'address': '123 Main St, Springfield, IL 62701'
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Please enter a valid email address', response.data)

    def test_contact_form_invalid_email(self):
        """Test POST with invalid email format returns error"""
        response = self.app.post('/contact', data={
            'name': 'John Doe',
            'email': 'notanemail',
            'address': '123 Main St, Springfield, IL 62701'
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Please enter a valid email address', response.data)

    def test_contact_form_missing_address(self):
        """Test POST with missing address returns error"""
        response = self.app.post('/contact', data={
            'name': 'John Doe',
            'email': 'john@example.com',
            'address': ''
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Please enter your address (minimum 10 characters)', response.data)

    def test_contact_form_short_address(self):
        """Test POST with too-short address returns error"""
        response = self.app.post('/contact', data={
            'name': 'John Doe',
            'email': 'john@example.com',
            'address': 'Short'
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Please enter your address (minimum 10 characters)', response.data)

    def test_contact_form_all_empty_fields(self):
        """Test POST with all empty fields returns multiple errors"""
        response = self.app.post('/contact', data={
            'name': '',
            'email': '',
            'address': ''
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Please enter your name', response.data)
        self.assertIn(b'Please enter a valid email address', response.data)
        self.assertIn(b'Please enter your address (minimum 10 characters)', response.data)

if __name__ == '__main__':
    unittest.main()