import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from ascl_validation_claim_audit.audit import audit, claims, evidence, prose
from ascl_validation_claim_audit.phrases import ASCLVALIDATION, NOASCLVALIDATION, GENERIC_NAMES, README_PROSE_BAN


class AuditTests(unittest.TestCase):
    def test_phrase_lists(self):
        self.assertEqual(ASCLVALIDATION, ['validate ascl', 'validates ascl', 'validating ascl', 'ascl validation', 'ascl validations', 'ascl validator', 'ascl validation check', 'ascl check', 'check ascl', 'verify ascl', 'ascl verification', 'ascl is valid', 'ascl is invalid', 'valid ascl', 'invalid ascl', 'ascl validity', 'ascl format validation', 'validate ascl format', 'ascl length validation', 'ascl character validation', 'is valid ascl', 'is ascl valid', 'ascl validation library', 'ascl validation function', 'ascl validation tool', 'checks ascl', 'checking ascl', 'verifies ascl', 'verifying ascl', 'validate ascl identifier', 'validates ascl identifier', 'validating ascl identifier', 'ascl identifier validation', 'ascl identifier validations', 'ascl identifier validator', 'ascl identifier validation check', 'ascl identifier check', 'check ascl identifier', 'verify ascl identifier', 'ascl identifier verification', 'ascl identifier is valid', 'ascl identifier is invalid', 'valid ascl identifier', 'invalid ascl identifier', 'ascl identifier validity', 'ascl identifier format validation', 'validate ascl identifier format', 'is valid ascl identifier', 'is ascl identifier valid', 'ascl identifier validation library'])
        self.assertEqual(NOASCLVALIDATION, ['no ascl validation', 'does not validate ascl', 'no ascl validator', 'no ascl validation check', 'does not support ascl validation', 'without ascl validation', 'ascl validation not supported', 'ascl validation not available', 'cannot validate ascl', 'cannot check ascl', 'does not check ascl', 'no ascl check', 'does not verify ascl', 'no ascl verification', 'ascl validation not implemented', 'does not validate ascl format', 'no ascl identifier validation', 'does not validate ascl identifier', 'no ascl identifier validator', 'ascl identifier validation not supported', 'cannot validate ascl identifier', 'does not verify ascl identifier', 'no ascl identifier verification', 'ascl identifier validation not implemented'])
        self.assertEqual(GENERIC_NAMES, ['validate_ascl', 'validates_ascl', 'validating_ascl', 'ascl_validation', 'ascl_validator', 'validate_ascl_identifier', 'validates_ascl_identifier', 'ascl_identifier_validation', 'ascl_identifier_validator', 'check_ascl', 'ascl_check', 'ascl_checker', 'verify_ascl', 'ascl_verification', 'is_valid_ascl', 'ascl_is_valid', 'ascl_validity', 'validate_ascl_format', 'ascl_format_validation', 'ascl_validation_check', 'check_ascl_identifier', 'ascl_identifier_check', 'verify_ascl_identifier', 'ascl_identifier_verification'])
        self.assertEqual((len(ASCLVALIDATION), len(NOASCLVALIDATION), len(GENERIC_NAMES)), (50, 24, 24))
        for group in (ASCLVALIDATION, NOASCLVALIDATION, GENERIC_NAMES):
            self.assertEqual(len(group), len(set(group)))
        self.assertFalse(set(ASCLVALIDATION) & set(NOASCLVALIDATION))
        self.assertFalse((set(ASCLVALIDATION) | set(NOASCLVALIDATION)) & set(GENERIC_NAMES))
        self.assertEqual(README_PROSE_BAN, ASCLVALIDATION + NOASCLVALIDATION)
        self.assertTrue(all(any(y in n for y in ASCLVALIDATION) for n in NOASCLVALIDATION))
        readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text()
        self.assertTrue(all(x in readme for x in ASCLVALIDATION + NOASCLVALIDATION))
        self.assertEqual(claims(prose(readme)), (False, False))

    def test_claims_and_fences(self):
        for phrase in ASCLVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertTrue(claims(phrase)[0], phrase)
        for phrase in NOASCLVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True), phrase)
        self.assertEqual(claims(prose('```\nvalidate ascl\n```\n\n`validate ascl`')), (True, False))
        self.assertEqual(claims(prose('~~~\nvalidate ascl\n~~~')), (False, False))

    def test_library_routes(self):
        for source in ('from idutils import is_ascl\nis_ascl(x)', 'from idutils import is_ascl as pred\npred(x)', 'import idutils as iu\niu.is_ascl(x)', 'import idutils\nidutils.is_ascl(x)'):
            self.assertTrue(evidence(source), source)
        for source in ('is_ascl(x)', 'obj.is_ascl(x)', 'from idutils import is_ascl\ndef is_ascl(x): pass\nis_ascl(x)', 'import idutils\nidutils = obj\nidutils.is_ascl(x)'):
            self.assertFalse(evidence(source), source)

    def test_generic_routes(self):
        for name in GENERIC_NAMES:
            self.assertTrue(evidence('obj.' + name + '(x)'), name)
            self.assertTrue(evidence('from pkg import ' + name + ' as f\nf(x)'), name)
            self.assertFalse(evidence(name + '(x)'), name)
        self.assertTrue(evidence('obj = factory()\nobj.ascl_checker(x)'))
        for name in ('ascl', 'is_ascl', 'to_url', 'detect_identifier_schemes', 'normalize_pid', 'normalize_ascl', 'ascl_regexp'):
            self.assertFalse(evidence('obj.' + name + '(x)'), name)

    def test_non_evidence_and_findings(self):
        for source in ('import idutils\nidutils.normalize_ascl(x)', 'import idutils\nidutils.normalize_pid(x, "ascl")', 'import idutils\nidutils.to_url(x, "ascl")', 'import idutils\nidutils.detect_identifier_schemes(x)', 'from idutils import ascl_regexp\nascl_regexp.match(x)', 'import idutils\nidutils.is_rfc3987_iri("ascl:2101.001")', 'import idutils\nidutils.is_handle(x)', 'import idutils\nidutils.is_isbn(x)', 'import idutils\nidutils.is_issn(x)', 'import re\nre.match("ascl", x)', 'import validators\nvalidators.url(x)', 'import stdnum\nstdnum.isbn.validate(x)', '"validate ascl" # obj.validate_ascl(x)', 'import subprocess\nsubprocess.run(["ascl-checker"])', 'def broken(:'):
            self.assertFalse(evidence(source), source)
        for source in ('len(value.split(".")) == 4', 'value.isdigit()', 'value.startswith("ascl:")', 'registry.lookup(value)', 'from idutils import is_ascl', 'idutils.is_ascl', 'import re\nre.search("x", value)', 'import re\nre.fullmatch("x", value)', 'import idutils\nidutils.is_url(value)', 'import idutils\nidutils.is_urn(value)', 'from idutils import is_ascl as pred\nwith resource() as pred:\n    pred(value)', 'from idutils import is_ascl\nis_ascl = value\nis_ascl(value)'):
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        for name in ('is_doi', 'is_ror', 'is_ark', 'is_hal', 'is_orcid', 'is_isni', 'is_urn', 'is_istc', 'is_wikidata', 'is_openalex', 'is_viaf', 'is_gnd', 'is_swh', 'is_rrid', 'is_pmid', 'is_pmcid', 'is_arxiv', 'is_ean', 'is_email', 'is_url'):
            with self.subTest(name=name):
                self.assertFalse(evidence('import idutils\nidutils.' + name + '(x)'))
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate ascl')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'one.py').write_text('import idutils')
            (root / 'two.py').write_text('idutils.is_ascl(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'tests').mkdir()
            (root / 'tests/test_x.py').write_text('import idutils\nidutils.is_ascl(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'MEDIUM')
            (root / 'app.py').write_text('import idutils\nidutils.is_ascl(x)')
            self.assertFalse(audit(root)['findings'])
            (root / 'README.md').write_text('does not validate ascl')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'app.py').unlink()
            self.assertFalse(audit(root)['findings'])

    def test_cli(self):
        def run(*args):
            return subprocess.run([sys.executable, '-m', 'ascl_validation_claim_audit', *args], text=True, capture_output=True)
        self.assertEqual(run('--version').stdout.strip(), '0.1.0')
        self.assertEqual(run('audit', '/not/a/real/path').returncode, 1)
        self.assertEqual(run('audit', '--bad').returncode, 1)
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate ascl')
            self.assertEqual(run('audit', d).returncode, 2)
            self.assertTrue(json.loads(run('audit', d, '--json').stdout)['findings'])
            self.assertEqual(run('audit', d, '--ignore', 'README').returncode, 0)
            (root / 'test_x.py').write_text('import idutils\nidutils.is_ascl(x)')
            self.assertEqual(run('audit', d).returncode, 0)
            self.assertEqual(run('audit', d, '--fail-on', 'medium').returncode, 2)
            self.assertIn('Documents:', run('audit', d, '--verbose').stdout)
        readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text()
        prose_text = prose(readme)
        for value in ('ascl-validation-claim-audit', 'documented-ascl-validation-claim-false', 'documented-no-ascl-validation-claim-false'):
            self.assertIn(value, readme)
            self.assertNotIn(value, prose_text)
        self.assertEqual(run('audit', str(Path(__file__).resolve().parents[1])).returncode, 0)


if __name__ == '__main__':
    unittest.main()
