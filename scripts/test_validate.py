import json
import re
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile
from validate import validate, ROOT
from package import package

class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)/'package'
        shutil.copytree(ROOT,self.root,ignore=shutil.ignore_patterns('.git','.venv','node_modules','.worktrees','.tmp','__pycache__','build'))
    def tearDown(self):
        self.temp.cleanup()
    def test_valid_package(self):
        self.assertEqual(validate(self.root),[])
    def test_broken_reference(self):
        (self.root/'README.md').write_text('[missing](does-not-exist.md)')
        self.assertTrue(any('broken' in error for error in validate(self.root)))

    def test_missing_skill(self):
        (self.root/'candidate-outreach/SKILL.md').unlink()
        self.assertTrue(any('paths' in error for error in validate(self.root)))
    def test_individual_install_cannot_require_sibling(self):
        path=self.root/'candidate-outreach/SKILL.md'
        path.write_text(path.read_text()+'\n[other](../job-intake/SKILL.md)\n')
        self.assertTrue(any('individual skill' in error for error in validate(self.root)))
    def test_invalid_metadata(self):
        path=self.root/'candidate-outreach/SKILL.md'
        path.write_text(re.sub(r'version: "[0-9.]+"','version: 12',path.read_text()))
        self.assertTrue(any('strings' in error for error in validate(self.root)))

    def test_plugin_cannot_omit_catalog_skill(self):
        path=self.root/'.cursor-plugin/plugin.json'
        manifest=json.loads(path.read_text())
        manifest['skills'].pop()
        path.write_text(json.dumps(manifest))
        self.assertTrue(any('plugin skills' in error for error in validate(self.root)))

    def test_recruiting_plugin_cannot_add_connector(self):
        path=self.root/'.codex-plugin/plugin.json'
        manifest=json.loads(path.read_text())
        manifest['mcpServers']='./.mcp.json'
        path.write_text(json.dumps(manifest))
        self.assertTrue(any('skills only' in error for error in validate(self.root)))

    def test_marketplace_cannot_require_authentication(self):
        path=self.root/'.agents/plugins/marketplace.json'
        manifest=json.loads(path.read_text())
        manifest['plugins'][0]['policy']['authentication']='ON_INSTALL'
        path.write_text(json.dumps(manifest))
        self.assertTrue(any('policy drift' in error for error in validate(self.root)))

    def test_invalid_catalog_version(self):
        path=self.root/'catalog.json'
        data=json.loads(path.read_text()); data['version']='next'
        path.write_text(json.dumps(data))
        self.assertTrue(any('release version' in error for error in validate(self.root)))

    def test_cursor_logo_must_exist(self):
        path=self.root/'.cursor-plugin/plugin.json'
        data=json.loads(path.read_text()); data['logo']='assets/missing.png'
        path.write_text(json.dumps(data))
        self.assertTrue(any('Cursor logo' in error for error in validate(self.root)))

    def test_package_builds_zip_with_all_skills_and_no_scripts(self):
        tracked=[str(p.relative_to(self.root)) for p in self.root.rglob('*') if p.is_file()]
        with patch('package.subprocess.check_output',return_value='\0'.join(tracked)):
            output=package(self.root)
        with ZipFile(output) as archive:
            names=archive.namelist()
            self.assertIn('.codex-plugin/plugin.json',names)
            self.assertEqual(sum(name.endswith('/SKILL.md') for name in names),10)
            self.assertFalse(any(name.startswith('scripts/') for name in names))

if __name__=="__main__":
    unittest.main()
