from django.test import SimpleTestCase
from django.urls import reverse
from .content import PROJECTS


class PortfolioChecks(SimpleTestCase):
    def test_home_and_filters(self):
        for tag, count in [('all',3),('web',2),('vision',2),('other',3)]:
            page = self.client.get('/', {'area':tag})
            self.assertContains(page,'Zeeshan Hassan')
            self.assertContains(page,f"{count} projects shown")
            self.assertEqual(page.content.count(b' hidden>\n      <div class="visual">'),3-count)

    def test_case_studies(self):
        for p in PROJECTS:
            page = self.client.get(reverse('project', args=[p['slug']]))
            self.assertContains(page, p['title'])
            self.assertContains(page, p['url'])
            for n,_ in p["stats"]:
                self.assertContains(page,n)
        self.assertEqual(self.client.get('/work/none/').status_code,404)

    def test_resume(self):
        response = self.client.get('/resume/')
        self.assertEqual(response['Content-Type'],'application/pdf')
        self.assertIn('attachment', response['Content-Disposition'])
        self.assertTrue(b''.join(response.streaming_content).startswith(b'%PDF-'))

    def test_public_assets(self):
        for u in ('/assets/logo.svg','/assets/site.css','/assets/portrait.png','/assets/site.js'):
            self.assertEqual(self.client.get(u).status_code,200)
        for u in ('/assets/../manage.py','/assets/../../portfolio/settings.py','/missing/'):
            self.assertEqual(self.client.get(u).status_code,404)

    def test_read_only(self):
        for url in ('/','/resume/', '/work/safevision/'):
            self.assertEqual(self.client.post(url).status_code,405)

