import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REDIRECT_URL = "https://manlenzzz.github.io/"


class RedirectSiteTest(unittest.TestCase):
    def test_root_index_redirects_to_main_homepage(self):
        index = (ROOT / "index.html").read_text()
        self.assertIn(REDIRECT_URL, index)
        self.assertIn('http-equiv="refresh"', index)
        self.assertIn('window.location.replace', index)

    def test_readme_explains_redirect_repository(self):
        readme = (ROOT / "README.md").read_text()
        self.assertIn('redirect', readme.lower())
        self.assertIn(REDIRECT_URL, readme)

    def test_archived_homepage_moves_off_root_path(self):
        about = (ROOT / '_pages' / 'about.md').read_text()
        self.assertIn('permalink: /homepage/', about)
        self.assertNotIn("permalink: /\n", about)
        


if __name__ == '__main__':
    unittest.main()
