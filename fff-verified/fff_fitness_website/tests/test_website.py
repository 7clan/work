from lxml import html
from odoo.tests import HttpCase, tagged


@tagged('post_install', '-at_install')
class TestFFFWebsite(HttpCase):
    def test_home_is_read_only_preview(self):
        response = self.url_open('/fff')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Feminine Force Fitness', response.text)
        self.assertIn('noindex', response.headers.get('X-Robots-Tag', ''))
        self.assertNotIn('/fff/checkout', response.text)

    def test_confirmed_package_catalogue(self):
        response = self.url_open('/fff')
        self.assertEqual(response.status_code, 200)
        page = html.fromstring(response.content)
        section = page.xpath('//section[@id="packages"]')[0]
        categories = {}
        for card in section.xpath('.//*[@data-package-category]'):
            key = card.get('data-package-category')
            categories[key] = [(int(p.get('data-sessions')), int(p.get('data-validity-days'))) for p in card.xpath('.//*[@data-sessions]')]
            self.assertEqual(card.xpath('.//a/@href'), ['#contact'])
            self.assertTrue(card.xpath('.//h3/@data-fff-ar'))
        self.assertEqual(categories, {'ems': [(8, 40), (12, 60), (16, 80), (32, 150)], 'personal': [(12, 30)], 'combo': [(20, 40), (40, 90)], 'duo-ems': [(16, 80), (24, 100)]})
        self.assertEqual(len(section.xpath('.//*[@data-sessions]')), 9)
        self.assertNotIn('price', section.text_content().lower())
        self.assertFalse(section.xpath('.//form|.//input|.//img'))
