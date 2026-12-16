import hashlib,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import vcs_adapter as a

class AdapterTests(unittest.TestCase):
    def test_missing_installation_holds(self):
        with tempfile.TemporaryDirectory() as p:
            self.assertEqual(a.main(["verify-installation","--studio-root",p]),1)
    def test_bad_hash_holds(self):
        with tempfile.TemporaryDirectory() as p:
            for n in a.PINS: (Path(p)/n).write_text("tampered")
            self.assertEqual(a.main(["verify-installation","--studio-root",p]),1)
    def test_verified_installation_no_render(self):
        with tempfile.TemporaryDirectory() as p:
            for n in a.PINS: (Path(p)/n).write_bytes(b"test fixture")
            with patch.dict(a.PINS,{n:hashlib.sha256(b"test fixture").hexdigest() for n in a.PINS}):
                with patch("vcs_adapter.subprocess.run") as run:
                    self.assertEqual(a.main(["verify-installation","--studio-root",p]),0)
                    run.assert_not_called()
    def test_plan_delegation_requires_verified_files(self):
        with tempfile.TemporaryDirectory() as p:
            with patch("vcs_adapter.subprocess.run") as run:
                self.assertEqual(a.main(["validate","--studio-root",p,"--mode","preview","--plan","missing.json"]),1)
                run.assert_not_called()
if __name__=="__main__":unittest.main()
