import unittest
import re
from prereq_parser import Normalizer


class TestGetTokens(unittest.TestCase):
    def test_one_course(self):
        inputs = ["ECO 2013", "CAP 3027", "COP 3502C"]
        outputs = [["ECO2013"], ["CAP3027"], ["COP3502C"]]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.get_parser_input(inputs[i]))

    def test_one_and(self):
        inputs = ["ECO 2013 and ECO 2023", "BSC 2010 and BSC 2011", "PSY 2012 & CLP 3144"]
        outputs = [["ECO2013", "AND", "ECO2023"], ["BSC2010", "AND", "BSC2011"], ["PSY2012", "AND", "CLP3144"]]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.get_parser_input(inputs[i]))

    def test_one_or(self):
        inputs = ["ECO 2013 or ECO 2023", "BSC 2010 or BSC 2011"]
        outputs = [["ECO2013", "OR", "ECO2023"], ["BSC2010", "OR", "BSC2011"]]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.get_parser_input(inputs[i]))
    
    def test_parenthesis(self):
        inputs = ["ECO 2013 and (ECO 2023C or ECO 1012)", "(BSC 2010 or BSC 2011)"]
        outputs = [["ECO2013", "AND", "(", "ECO2023C", "OR", "ECO1012", ")"], ["(", "BSC2010", "OR", "BSC2011", ")"]]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.get_parser_input(inputs[i]))
    
    def test_no_course_code(self):
        inputs = ["instructor permission", "prior arrangement with advisor", "Sophomore standing or higher", "AL senior", "junior standing, upper division GPA of 3.75 or higher and completed honors thesis proposal ", "APK major with 3, 4, 6, or 7 classification"]
        for i in range(len(inputs)):
            with self.subTest(i= i):
                self.assertEqual(["OTHER"], Normalizer.get_parser_input(inputs[i]))
    
    def test_min_grade(self):
        inputs = ["ECO 2013 with minimum grade of C", "(BSC 2010 and BSC 2011 with minimum grades of C)", "PSY 2012 with a minimum grade of C", "PSY 2012 & CLP 3144 & STA 2023 all with a minimum grade of C."]
        outputs = [["ECO2013", "AND", "OTHER"], ["(", "BSC2010", "AND", "BSC2011", "AND", "OTHER", ")"], ["PSY2012", "AND", "OTHER"], ["PSY2012", "AND", "CLP3144", "AND", "STA2023", "AND", "OTHER"]]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.get_parser_input(inputs[i]))

    def test_grade_standing(self):
        inputs = ["Sophomore standing higher.", "CCJ 3024 and junior standing or higher", "PHI 2010 or senior standing"]
        outputs = [["OTHER"], ["CCJ3024", "AND", "OTHER", "OR", "OTHER"], ["PHI2010", "OR", "OTHER"]]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.get_parser_input(inputs[i]))

    def test_major(self):
        inputs = ["APK major", "CCJ 3024 and Liberal arts and sciences major of junior standing or higher", "PHI 2010, 3LS or 4LS major"]
        outputs = [["OTHER"], ["CCJ3024", "AND", "OTHER", "AND", "OTHER", "OR", "OTHER"], ["PHI2010", "AND", "OTHER", "OR", "OTHER"]]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.get_parser_input(inputs[i]))
    
    def test_edge_case(self):
        input = "(ART 2353C or ART 2305C or ART 2374C or ART 2330C) and a (BFA Art or BA Art or BFA Graphic Design major) and must have passed sophomore portfolio review."
        output = ["(", "ART2353C", "OR", "ART2305C", "OR", "ART2374C", "OR", "ART2330C", ")", "AND", "OTHER", "AND", "(", "OTHER", "OR", "OTHER", "OR", "OTHER", ")", "AND", "OTHER"]
        self.assertEqual(output, Normalizer.get_parser_input(input))

    def test_missing_or_and(self):
        input = "PHY 2948;(ENC 1011 ABC 2311) all with a grade of C or higher"
        output = ["PHY2948", "AND", "(", "ENC1011", "AND", "ABC2311", ")", "AND", "OTHER", "OR", "OTHER"]
        self.assertEqual(output, Normalizer.get_parser_input(input))

    def test_and_or_part_of_word(self):
        input = "MUL 2010 or experience playing in a band of organs"
        output = ["MUL2010", "OR", "OTHER"]
        self.assertEqual(output, Normalizer.get_parser_input(input))

    def test_plus_as_and(self):
        input = "[STA2023+PSY2012+PHC4101 + (Health Science or Public Health or Communication Sciences and Disorders)] OR [(STA2023 + PSY2012 + (Health Professions or Rehabilitation)]"
        output = ["(", "STA2023", "AND", "OTHER", "AND", "PSY2012", "AND", "OTHER", "AND", "PHC4101", "AND", "(", "OTHER", "OR", "OTHER", "OR", "OTHER", "AND", "OTHER", ")", ")", "OR", "(", "(", "STA2023", "AND", "PSY2012", "AND", "(", "OTHER", "OR", "OTHER", ")", ")", ")"]
        self.assertEqual(output, Normalizer.get_parser_input(input))

    def test_plus_l(self):
        input = "PHY 2048+L or BSC 2058+L"
        output = ["PHY2048", "AND", "PHY2048L", "OR", "BSC2058", "AND", "BSC2058L"]
        self.assertEqual(output, Normalizer.get_parser_input(input))

    def test_dont_capture_random_3_nums(self):
        input = "Any of the following: minimal acceptable score on the online mathematics placement exam; a grade of C in a MAC course numbered 1147 or higher; AP credit for MAC 2311; IB credit for a MAC course numbered 1147 or higher. Any course grades; AP or IB scores used to meet this prerequisite must be on file at UF by registration."
        self.assertEqual(False, "RED1147" in Normalizer.get_parser_input(input))

if __name__ == '__main__':
    unittest.main()