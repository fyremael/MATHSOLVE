import hashlib,importlib.util,io,json,tempfile,time,unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]/"handoffs/QTR-C90-SWARM-001/packet"
spec=importlib.util.spec_from_file_location("qtr_packet",ROOT/"run_shard.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
JOB=json.loads((ROOT/"QTR-C90-QUAL-SP-C002-B000-IA-001.json").read_text())
class Tests(unittest.TestCase):
    def test_exact_release(self):
        url,n,h=m.release_identity(JOB)
        self.assertTrue(url.endswith("/10442610733.zip"))
        self.assertEqual(n,1123440662)
        self.assertEqual(h,JOB["archive_sha256"])
        for key,val in [("graph_sha256","0"*64),("archive_sha256","0"*64),("qualification_only",False),("archive_transport","unknown")]:
            with self.assertRaises(ValueError):m.release_identity(dict(JOB,**{key:val}))
    def test_verified_download(self):
        data=b"archive fixture";h=hashlib.sha256(data).hexdigest()
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"graph.zip"
            with patch.object(m,"release_identity",return_value=("https://example.invalid/archive",len(data),h)),patch.object(m.urllib.request,"urlopen",return_value=io.BytesIO(data)),patch.object(m.sp,"run") as legacy:
                m.stage_archive(JOB,p,time.time()+1800)
                self.assertEqual(p.read_bytes(),data);legacy.assert_not_called()
            self.assertFalse(p.with_suffix(".partial").exists())
    def test_corrupt_truncated_oversized(self):
        for data in (b"baad",b"goo",b"goods"):
            with tempfile.TemporaryDirectory() as td:
                p=Path(td)/"graph.zip"
                with patch.object(m,"release_identity",return_value=("https://example.invalid/archive",4,hashlib.sha256(b"good").hexdigest())),patch.object(m.urllib.request,"urlopen",return_value=io.BytesIO(data)):
                    with self.assertRaises(ValueError):m.stage_archive(JOB,p,time.time()+1800)
                self.assertFalse(p.exists());self.assertFalse(p.with_suffix(".partial").exists())
    def test_expired_budget(self):
        with tempfile.TemporaryDirectory() as td,patch.object(m.urllib.request,"urlopen") as fetch:
            with self.assertRaises(ValueError):m.stage_archive(JOB,Path(td)/"graph.zip",time.time()+10)
            fetch.assert_not_called()
if __name__=="__main__":unittest.main()
