import unittest
from util_classes import ProgramsWebsite

class TestUrlScraper(unittest.TestCase):
    def testMajorUrls(self):
        inputs = ["/UGRD/colleges-schools/UGLAS/STA_BA_BS/", "/UGRD/colleges-schools/UGAGL/IS_BS07/", "/UGRD/colleges-schools/UGAGL/ANS_BS/", "/UGRD/colleges-schools/UGLAS/ATY_BA_ASP_BS/"]
        outputs = [2, 1, 4, 2]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], len(ProgramsWebsite.scrape_program_url("major", inputs[i])))
    
    def testMinorUrls(self):
        inputs = ["/UGRD/colleges-schools/UGENG/MSE_UMN/", "/UGRD/colleges-schools/UGAGL/IS_BS07/", "/UGRD/academic-programs/military-science/military-science-leadership/"]
        outputs = [1, 1, 1]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], len(ProgramsWebsite.scrape_program_url("minor", inputs[i])))

    def testCertUrls(self):
        inputs = ["/UGRD/colleges-schools/UGAGL/AGL_UCT11/", "/UGRD/colleges-schools/UGJRC/JRC_UCT01/", "/UGRD/colleges-schools/UGLAS/LAS_UCT27/"]
        outputs = [1, 1, 1]
        for i in range(len(inputs)):
            with self.subTest(i = i):
                self.assertEqual(outputs[i], len(ProgramsWebsite.scrape_program_url("certificate", inputs[i])))

if __name__ == '__main__':
    unittest.main()