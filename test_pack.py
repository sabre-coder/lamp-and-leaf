"""Check distribution structure, names and passive content without installing."""
import io
import json
from pathlib import Path
import re
import stat
import unittest
import xml.etree.ElementTree as ET
from zipfile import ZipFile

import icons


def packet():
    payload = io.BytesIO()
    icons.build(payload)
    return payload.getvalue()


class IconTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.binary = packet()
        cls.archive = ZipFile(io.BytesIO(cls.binary))
        cls.root = icons.PACK['id']+'/'

    @classmethod
    def tearDownClass(cls):
        cls.archive.close()

    def test_output(self):
        self.assertEqual(self.binary, packet())
        built = Path(__file__).with_name('dist')/(icons.PACK['id']+'.zip')
        if built.is_file():
            self.assertEqual(built.read_bytes(), self.binary)

    def test_files(self):
        self.assertIsNone(self.archive.testzip())
        entries = self.archive.infolist()
        self.assertLessEqual(len(self.binary), 25*1024**2)
        self.assertLessEqual(len(entries), 512)
        self.assertEqual(len(entries), len(icons.ART)+1)
        self.assertLessEqual(sum(item.file_size for item in entries), 50*1024**2)
        self.assertEqual(len({item.filename.lower() for item in entries}),len(entries))
        for item in entries:
            self.assertRegex(item.filename, r'^zen-lamp-and-leaf/(pack\.json|[a-zA-Z0-9][a-zA-Z0-9._-]{0,127}\.svg)$')
            self.assertTrue(stat.S_ISREG(item.external_attr >> 16))
            self.assertEqual(item.external_attr >> 16 & 0o111, 0)
            self.assertLessEqual(item.file_size, 5*1024**2)

    def test_manifest(self):
        meta = self.archive.read(self.root+'pack.json')
        self.assertLessEqual(len(meta), 65536)
        pack = json.loads(meta)
        self.assertIs(pack['color'], False)
        self.assertIs(type(pack['schema_version']),int)
        self.assertEqual(pack['schema_version'],1)
        self.assertEqual(pack['id']+'/', self.root)
        for field in ['id','name','version','author']:
            self.assertIsInstance(pack[field],str)
            self.assertTrue(0 < len(pack[field]) <= 160)

    def test_passive_paths(self):
        ns = '{http://www.w3.org/2000/svg}'
        number = r'[0-9]+(?:[.][0-9]+)?'
        allowed = {'path':{'d','stroke-width','fill-rule','stroke','fill'},
                   'circle':{'cx','cy','r','stroke','fill'}}
        for name in icons.ART:
            with self.subTest(name=name):
                data = self.archive.read(self.root+name+'.svg')
                self.assertNotIn(b'<!DOCTYPE',data)
                self.assertIn(b'MIT License',data)
                root = ET.fromstring(data)
                self.assertEqual(root.tag,ns+'svg')
                self.assertEqual(root.attrib,{'width':'32','height':'32','viewBox':'0 0 32 32',
                    'fill':'none','stroke':'#000','stroke-width':'2.6',
                    'stroke-linejoin':'round','stroke-linecap':'round'})
                self.assertGreater(len(root),0)
                for child in root:
                    self.assertEqual(len(child),0)
                    kind = child.tag[len(ns):]
                    self.assertEqual(child.tag,ns+kind)
                    self.assertIn(kind,allowed)
                    self.assertFalse(set(child.attrib)-allowed[kind])
                    for k,v in child.attrib.items():
                        if k == 'd':
                            self.assertRegex(v,r'^M[MLZQVHACS0-9 .-]+$')
                        elif k in {'fill','stroke','fill-rule'}:
                            self.assertIn(v,['#000','none','evenodd'])
                        else:
                            self.assertIsNotNone(re.fullmatch(number,v))

    def test_different_states(self):
        families = ['battery_empty battery_low battery_half battery_high battery_full battery_charging',
                    'bookmark bookmark_outline bookmark_remove', 'fullscreen fullscreen_exit',
                    'star star.filled', 'zoom_in zoom_out', 'chevron.left chevron.right',
                    'settings_wifi settings_wifi_off','pin pin_remove','bell bell_off']
        for group in families:
            self.assertEqual(len(set(icons.ART[n] for n in group.split())),len(group.split()))


if __name__ == '__main__':
    unittest.main()
