import unittest

def add(a, b):
    return a + b

class AddTests(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(add(2, 3), 5)

    def test_negative(self):
        self.assertEqual(add(-1, -1), -2)

    def test_type_error(self):
        with self.assertRaises(TypeError):
            add("a", 1)

suite = unittest.defaultTestLoader.loadTestsFromTestCase(AddTests)
result = unittest.TextTestRunner(stream=open("/dev/null", "w"), verbosity=0).run(suite)
print("tests run:", result.testsRun, "failures:", len(result.failures), "errors:", len(result.errors))
