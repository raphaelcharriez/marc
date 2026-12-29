import unittest,tempfile,shutil
from bench import *
from explore import model
class Tests(unittest.TestCase):
    def test_demo(self):
        p=analyze(ROOT/'demo')
        self.assertEqual(p['origin'],'synthetic')
        self.assertTrue(1000<p['spring']['k']<1100)
        self.assertLess(max(p['wheel']['validation_rmse'].values()),2)
    def test_empty(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(ValueError):analyze(Path(folder))
    def test_wrong_source_and_edit(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp)/'run'
            shutil.copytree(next((ROOT/'demo').glob('*-wheel-*')),folder)
            with self.assertRaises(ValueError):read(folder,'bench')
            (folder/'trace.csv').write_text('truncated')
            with self.assertRaises(ValueError):read(folder,'synthetic')
    def test_fit_known(self):
        t=np.arange(0,2,.05);u=np.sin(t*7)
        y=predict(t,u,[.9,.09,.05])
        err,p=fit([(t,u,y)])
        self.assertLess(err,.01)
        self.assertAlmostEqual(p[0],.9,places=2)
    def test_spring_stops_and_mass(self):
        m=model(1040,6)
        self.assertAlmostEqual(m.body_mass.sum(),1.1249,places=4)
        for s in 'LR':
            self.assertAlmostEqual(m.body(s+'slide').mass[0],.055)
            np.testing.assert_allclose(m.joint(s+'spring').range,[-.0022,.0022])
    def test_binding(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'bad.csv'
            p.write_text((ROOT/'demo/spring.csv').read_text().replace('18.4','19.8'))
            with self.assertRaises(ValueError):spring(p)
if __name__=='__main__':unittest.main()
