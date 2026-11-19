import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REDIRECT_URL = "https://changhaizhou98.github.io/"


class RedirectSiteTest(unittest.TestCase):
    def test_root_index_redirects_to_main_homepage(self):
        index = (ROOT / "index.html").read_text()
        self.assertIn(f'http-equiv="refresh" content="0; url={REDIRECT_URL}"', index)
        self.assertIn(f'rel="canonical" href="{REDIRECT_URL}"', index)
        self.assertIn(f"window.location.replace('{REDIRECT_URL}')", index)
        self.assertIn(f'<a href="{REDIRECT_URL}">', index)

    def test_readme_explains_redirect_repository(self):
        readme = (ROOT / "README.md").read_text()
        self.assertIn('redirect', readme.lower())
        self.assertIn(f']({REDIRECT_URL})', readme)

    def test_archived_homepage_moves_off_root_path(self):
        about = (ROOT / '_pages' / 'about.md').read_text()
        self.assertIn('permalink: /homepage/', about)
        self.assertNotIn("permalink: /\n", about)
        


if __name__ == '__main__':
    unittest.main()
