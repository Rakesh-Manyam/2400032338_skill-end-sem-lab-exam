import unittest
from src.features.course_registration import CourseRegistration

class TestCourseRegistration(unittest.TestCase):

    def setUp(self):
        self.course_registration = CourseRegistration()

    def test_register_course(self):
        result = self.course_registration.register("CS101")
        self.assertTrue(result)

    def test_unregister_course(self):
        self.course_registration.register("CS101")
        result = self.course_registration.unregister("CS101")
        self.assertTrue(result)

    def test_register_invalid_course(self):
        result = self.course_registration.register("INVALID")
        self.assertFalse(result)

if __name__ == '__main__':
    unittest.main()