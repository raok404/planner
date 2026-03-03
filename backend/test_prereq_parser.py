import unittest
from prereq_parser import Normalizer, Parser

class TestNormalizeString(unittest.TestCase):
    def test_one_course(self):
        inputs = ["ECO 2013", "CAP 3027", "COP 3502C"]
        outputs = ["ECO2013", "CAP3027", "COP3502C"]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.normalize(inputs[i]))

    def test_one_and(self):
        inputs = ["ECO 2013 and ECO 2023", "BSC 2010 and BSC 2011", "PSY 2012 & CLP 3144"]
        outputs = ["ECO2013 AND ECO2023", "BSC2010 AND BSC2011", "PSY2012 AND CLP3144"]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.normalize(inputs[i]))

    def test_one_or(self):
        inputs = ["ECO 2013 or ECO 2023", "BSC 2010 or BSC 2011"]
        outputs = ["ECO2013 OR ECO2023", "BSC2010 OR BSC2011"]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.normalize(inputs[i]))
    
    def test_parenthesis(self):
        inputs = ["ECO 2013 and (ECO 2023C or ECO 1012)", "(BSC 2010 or BSC 2011)"]
        outputs = ["ECO2013 AND ( ECO2023C OR ECO1012 )", "( BSC2010 OR BSC2011 )"]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.normalize(inputs[i]))


class TestTokenizeString(unittest.TestCase):
    def test_one_course(self):
        inputs = ["ECO 2013", "CAP 3027", "COP 3502C"]
        outputs = [["ECO2013"], ["CAP3027"], ["COP3502C"]]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.normalize(inputs[i]).split())

    def test_one_and(self):
        inputs = ["ECO 2013 and ECO 2023", "BSC 2010 and BSC 2011", "PSY 2012 & CLP 3144"]
        outputs = [["ECO2013", "AND", "ECO2023"], ["BSC2010", "AND", "BSC2011"], ["PSY2012", "AND", "CLP3144"]]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.normalize(inputs[i]).split())

    def test_one_or(self):
        inputs = ["ECO 2013 or ECO 2023", "BSC 2010 or BSC 2011"]
        outputs = [["ECO2013", "OR", "ECO2023"], ["BSC2010", "OR", "BSC2011"]]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.normalize(inputs[i]).split())
    
    def test_parenthesis(self):
        inputs = ["ECO 2013 and (ECO 2023C or ECO 1012)", "(BSC 2010 or BSC 2011)"]
        outputs = [["ECO2013", "AND", "(", "ECO2023C", "OR", "ECO1012", ")"], ["(", "BSC2010", "OR", "BSC2011", ")"]]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.normalize(inputs[i]).split())
    

class TestParser(unittest.TestCase):
    def test_parser_for_exceptions(self):
        inputs = ["ECO 2013 and ECO 2023", "BSC 2010 and BSC 2011", "PSY 2012 & CLP 3144"]
        inputs += ["ECO 2013", "CAP 3027", "COP 3502C"]
        inputs += ["ECO 2013 or ECO 2023", "BSC 2010 or BSC 2011"]
        inputs += ["ECO 2013 and (ECO 2023C or ECO 1012)", "(BSC 2010 or BSC 2011)"]

        for i in range(len(inputs)):
            with self.subTest(i = i):
                tokens = Normalizer.normalize(inputs[i]).split()
                parse = Parser(tokens)

                self.assertEqual(True, True)

if __name__ == '__main__':
    unittest.main()