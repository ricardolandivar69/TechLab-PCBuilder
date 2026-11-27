import unittest
from builder.gallery import get_gallery, get_hardware

class GalleryTests(unittest.TestCase):
    def test_three_exact_links(self):
        self.assertEqual([x['link'] for x in get_gallery()], [
            'https://www.instagram.com/p/DFvv3eFxn2J/',
            'https://www.instagram.com/p/DE0DW2qx94a/',
            'https://www.instagram.com/p/C0SRtJFrUu3/',
        ])

    def test_links_open_original_posts(self):
        self.assertTrue(all(x['direct_reel'] for x in get_gallery()))

    def test_hardware_gallery_preserved(self):
        self.assertEqual(len(get_hardware()), 3)

    def test_missing_cover_is_not_mislabeled(self):
        self.assertTrue(all((x['image'] is None or x['image'].split('/')[-1].startswith('reel-')) for x in get_gallery()))

if __name__ == '__main__':
    unittest.main()
