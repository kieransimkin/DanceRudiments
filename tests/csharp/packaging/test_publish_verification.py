"""Regression checks for delayed NuGet.org indexing."""
import inspect
import contextlib
import io
import tempfile
import urllib.error
import zipfile
from unittest.mock import patch
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("csharp_package", ROOT / "tools/csharp_package.py")
package = importlib.util.module_from_spec(spec)
spec.loader.exec_module(package)


class PublishVerificationTests(unittest.TestCase):
    def test_default_indexing_window_is_about_fifteen_minutes(self):
        signature = inspect.signature(package.verify_published)
        self.assertEqual(signature.parameters["attempts"].default, 60)
        self.assertEqual(signature.parameters["delay_seconds"].default, 15)

    def test_invalid_retry_configuration_is_rejected_before_package_access(self):
        with self.assertRaises(ValueError):
            package.verify_published(Path("missing.nupkg"), "nuget.org", attempts=0)
        with self.assertRaises(ValueError):
            package.verify_published(Path("missing.nupkg"), "nuget.org", delay_seconds=-1)

    def test_manual_verification_accepts_an_explicit_release_version(self):
        with self.assertRaises(FileNotFoundError):
            package.verify_published(Path("missing.nupkg"), "nuget.org", "0.2.0", attempts=1, delay_seconds=0)
        with self.assertRaises(ValueError):
            package.verify_published(Path("missing.nupkg"), "nuget.org", "v0.2", attempts=1, delay_seconds=0)


    def make_package(self, path, payload=b'original', signed=False):
        with zipfile.ZipFile(path, 'w') as archive:
            archive.writestr('lib/fixture.dll', payload)
            if signed:
                archive.writestr('.signature.p7s', b'repository signature')

    def test_retry_progress_reports_http_status_and_success(self):
        with tempfile.TemporaryDirectory() as folder:
            local, remote = Path(folder)/'local.nupkg', Path(folder)/'remote.nupkg'
            self.make_package(local)
            self.make_package(remote, signed=True)
            error = urllib.error.HTTPError('https://example.invalid/', 404, 'Not Found', {}, None)
            progress = io.StringIO()
            with patch.object(package.urllib.request, 'urlopen',
                              side_effect=[error, io.BytesIO(remote.read_bytes())]), \
                    patch.object(package.time, 'sleep') as sleep, \
                    contextlib.redirect_stderr(progress):
                package.verify_published(local, 'nuget.org', '0.5.0', attempts=2, delay_seconds=15)
            sleep.assert_called_once_with(15)
            output = progress.getvalue()
            self.assertIn('attempt 1/2', output)
            self.assertIn('HTTP 404', output)
            self.assertIn('retrying in 15s', output)
            self.assertIn('attempt 2/2', output)
            self.assertIn('comparing package members', output)
            self.assertIn('elapsed', output)

    def test_exhausted_attempts_report_actual_time_and_do_not_claim_upload(self):
        with tempfile.TemporaryDirectory() as folder:
            local = Path(folder)/'local.nupkg'
            self.make_package(local)
            error = urllib.error.HTTPError('https://example.invalid/', 503, 'Unavailable', {}, None)
            progress = io.StringIO()
            with patch.object(package.urllib.request, 'urlopen', side_effect=error), \
                    patch.object(package.time, 'sleep') as sleep, \
                    contextlib.redirect_stderr(progress):
                with self.assertRaisesRegex(RuntimeError, '2 attempts .*HTTP 503'):
                    package.verify_published(local, 'nuget.org', '0.5.0', attempts=2, delay_seconds=0)
            sleep.assert_called_once_with(0)
            self.assertIn('retry limit reached', progress.getvalue())

    def test_payload_mismatch_still_fails_immediately(self):
        with tempfile.TemporaryDirectory() as folder:
            local, remote = Path(folder)/'local.nupkg', Path(folder)/'remote.nupkg'
            self.make_package(local)
            self.make_package(remote, payload=b'wrong')
            with patch.object(package.urllib.request, 'urlopen', return_value=io.BytesIO(remote.read_bytes())), \
                    patch.object(package.time, 'sleep') as sleep:
                with self.assertRaisesRegex(ValueError, 'payload differs'):
                    package.verify_published(local, 'nuget.org', '0.5.0', attempts=2)
            sleep.assert_not_called()

    def test_manual_verification_cli_passes_explicit_version(self):
        with patch('sys.argv', ['csharp_package.py', 'verify-published', 'existing.nupkg', '--version', '0.2.0']), \
                patch.object(package, 'verify_published') as verify:
            package.main()
        verify.assert_called_once_with(Path('existing.nupkg'), 'nuget.org', '0.2.0')


if __name__ == "__main__":
    unittest.main()
