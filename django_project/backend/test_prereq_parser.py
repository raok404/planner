import unittest
import json
from prereq_parser import Normalizer, RecursiveDescentParser

class TestNormalizeString(unittest.TestCase):
    def test_one_course(self):
        inputs = ["ECO 2013", "CAP 3027", "COP 3502C"]
        outputs = ["ECO2013", "CAP3027", "COP3502C"]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.get_parseable_string(inputs[i]))

    def test_one_and(self):
        inputs = ["ECO 2013 and ECO 2023", "BSC 2010 and BSC 2011", "PSY 2012 & CLP 3144"]
        outputs = ["ECO2013 AND ECO2023", "BSC2010 AND BSC2011", "PSY2012 AND CLP3144"]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.get_parseable_string(inputs[i]))

    def test_one_or(self):
        inputs = ["ECO 2013 or ECO 2023", "BSC 2010 or BSC 2011"]
        outputs = ["ECO2013 OR ECO2023", "BSC2010 OR BSC2011"]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.get_parseable_string(inputs[i]))
    
    def test_parenthesis(self):
        inputs = ["ECO 2013 and (ECO 2023C or ECO 1012)", "(BSC 2010 or BSC 2011)"]
        outputs = ["ECO2013 AND ( ECO2023C OR ECO1012 )", "( BSC2010 OR BSC2011 )"]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.get_parseable_string(inputs[i]))


class TestTokenizeString(unittest.TestCase):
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
        inputs = ["ECO 2013 and (ECO 2023C or ECO 1012)", "(BSC 2010 or BSC 2011)", "ECO 2013 or ((ECO 1012 or PHY2045) and EGL2034)"]
        outputs = [["ECO2013", "AND", "(", "ECO2023C", "OR", "ECO1012", ")"], ["(", "BSC2010", "OR", "BSC2011", ")"],
                   ["ECO2013", "OR", "(", "(", "ECO1012", "OR", "PHY2045", ")", "AND", "EGL2034", ")"]]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], Normalizer.get_parser_input(inputs[i]))
    

class TestParser(unittest.TestCase):
    def test_parser_for_exceptions(self):
        inputs = ["ECO 2013 and ECO 2023", "BSC 2010 and BSC 2011", "PSY 2012 & CLP 3144"]
        inputs += ["ECO 2013", "CAP 3027", "COP 3502C"]
        inputs += ["ECO 2013 or ECO 2023", "BSC 2010 or BSC 2011"]
        inputs += ["ECO 2013 and (ECO 2023C or ECO 1012)", "(BSC 2010 or BSC 2011)"]
        inputs += ["ECO 2013 or ((ECO 1012 or PHY2045) and EGL2034)"]
        inputs += ["ECO 2013 or (ECO 1012 and PHY2045) or (EGL2034 and MAC 2311)"]
        inputs += ["instructor permission"]
        inputs += ["PHI 2010, 3LS or 4LS major"]
        inputs += ["PSY 2012 & CLP 3144 & STA 2023 all with a minimum grade of C."]
        inputs += ["PST 2000+L or ENC2001 with a grade of C or music major."]

        for i in range(len(inputs)):
            with self.subTest(i = i):
                tokens = Normalizer.get_parser_input(inputs[i])
                parse = RecursiveDescentParser(tokens)
                parse.print_tree()

                self.assertEqual(True, True)

class TestNodeEvaluate(unittest.TestCase):
    def test_evaluate_course(self):
        input1 = ["ECO 2013", "CAP 3027", "COP 3502C"]
        input2 = ["ECO2013", "", "COP3502C"]
        outputs = [True, False, True]
        for i in range(len(input1)):
            with self.subTest(i = i):
                tokens = Normalizer.get_parser_input(input1[i])
                parse = RecursiveDescentParser(tokens)
                self.assertEqual(outputs[i], parse.get_node().evaluate(input2[i]))
    
    def test_evaluate_and(self):
        input1 = ["ECO 2013 and COP 3503C", "CAP 3027 and BSC 2011", "COP 3502C and IDS 2935"]
        input2 = ["ECO2013 COP3503C", "", "COP3502C"]
        outputs = [True, False, False]
        for i in range(len(input1)):
            with self.subTest(i = i):
                tokens = Normalizer.get_parser_input(input1[i])
                parse = RecursiveDescentParser(tokens)
                node = parse.get_node()
                node.print()
                self.assertEqual(outputs[i], node.evaluate(input2[i]))

    def test_evaluate_or(self):
        input1 = ["ECO 2013 or COP 3503C", "CAP 3027 or BSC 2011", "COP 3502C or IDS 2935"]
        input2 = ["ECO2013 COP3503C", "COP2345", "COP3502C"]
        outputs = [True, False, True]
        for i in range(len(input1)):
            with self.subTest(i = i):
                tokens = Normalizer.get_parser_input(input1[i])
                parse = RecursiveDescentParser(tokens)
                node = parse.get_node()
                node.print()
                self.assertEqual(outputs[i], node.evaluate(input2[i]))

    def test_evaluate_parenthesis(self):
        input1 = ["ECO 2013 or (COP 3503C and COT3100)", "ECO 2013 or (COP 3503C and COT3100)", "ECO 2013 or (COP 3503C and COT3100)"]
        input2 = ["ECO2013 COP3503C", "COP2345", "COP3503C COT3100"]
        outputs = [True, False, True]
        for i in range(len(input1)):
            with self.subTest(i = i):
                tokens = Normalizer.get_parser_input(input1[i])
                parse = RecursiveDescentParser(tokens)
                node = parse.get_node()
                node.print()
                self.assertEqual(outputs[i], node.evaluate(input2[i]))
    
    def test_evaluate_other(self):
        input1 = ["instructor permission",
                  "instructor permission",
                  "PHI 2010, 3LS or 4LS major",
                  "PHI 2010, 3LS or 4LS major",
                  "PSY 2012 & CLP 3144 & STA 2023 all with a minimum grade of C.",
                  "PSY 2012 & CLP 3144 & STA 2023 all with a minimum grade of C."]
        input2 = ["", "PHY2040", "PHI2010", "ENC2100", "PSY2012 CLP3144 STA2023", "PSY2012"]
        outputs = [False, False, True, False, True, False]
        for i in range(len(input1)):
            with self.subTest(i = i):
                tokens = Normalizer.get_parser_input(input1[i])
                parse = RecursiveDescentParser(tokens)
                node = parse.get_node()
                node.print()
                self.assertEqual(outputs[i], node.evaluate(input2[i]))

class TestNodeJsonify(unittest.TestCase):
    def test_one_node(self):
        inputs = ["ECO 2013", "econ major", "ENC 1101"]
        outputs = [{"type": "COURSE", "value": "ECO2013"}, {"type": "OTHER", "value": ""}, {"type": "COURSE", "value": "ENC1101"}]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                parse = RecursiveDescentParser(Normalizer.get_parser_input(inputs[i]))
                json_value = parse.get_node().get_json()
                self.assertEqual(json.dumps(outputs[i]), json_value)
    
    def test_and_or_simple(self):
        inputs = ["ECO 2013 and major in econ", "AP language credit and ENC 1101", "ENC 1101 and PSY 2014", "COP3503C or COT3100", "COT3100 or other proof course"]
        outputs = [{"type": "AND", "children": [{"type": "COURSE", "value": "ECO2013"}, {"type": "OTHER", "value": ""}]},
                   {"type": "AND", "children": [{"type": "OTHER", "value": ""}, {"type": "COURSE", "value": "ENC1101"}]},
                   {"type": "AND", "children": [{"type": "COURSE", "value": "ENC1101"}, {"type": "COURSE", "value": "PSY2014"}]},
                   {"type": "OR", "children": [{"type": "COURSE", "value": "COP3503C"}, {"type": "COURSE", "value": "COT3100"}]},
                   {"type": "OR", "children": [{"type": "COURSE", "value": "COT3100"}, {"type": "OTHER", "value": ""}]}
                   ]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                parse = RecursiveDescentParser(Normalizer.get_parser_input(inputs[i]))
                json_value = parse.get_node().get_json()
                self.assertEqual(json.dumps(outputs[i]), json_value)

if __name__ == '__main__':
    unittest.main()