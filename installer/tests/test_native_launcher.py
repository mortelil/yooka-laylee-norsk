from pathlib import Path
import os,shutil,subprocess,tempfile,unittest

@unittest.skipIf(os.name=='nt','Native Linux launcher')
class NativeLauncherTests(unittest.TestCase):
    def test_alias_is_idempotent_and_never_replaces_foreign_files(self):
        with tempfile.TemporaryDirectory(prefix='yooka space ') as temp:
            root=Path(temp);native=root/'BepInEx/native';native.mkdir(parents=True)
            mono=root/'YookaLaylee_Data/Mono/x86_64/libmono.so';mono.parent.mkdir(parents=True);mono.write_bytes(b'test')
            script=native/'prepare_mono.sh';shutil.copyfile(Path(__file__).resolve().parents[2]/'mod/prepare_mono.sh',script)
            def run():return subprocess.run(['sh',str(script)],capture_output=True)
            self.assertEqual(run().returncode,0)
            alias=native/'libmonosgen-2.0.so';self.assertEqual(alias.resolve(),mono)
            self.assertEqual(run().returncode,0)
            alias.unlink();alias.write_bytes(b'foreign')
            self.assertNotEqual(run().returncode,0);self.assertEqual(alias.read_bytes(),b'foreign')
            alias.unlink();alias.symlink_to('/tmp/foreign-mono')
            self.assertNotEqual(run().returncode,0);self.assertEqual(os.readlink(alias),'/tmp/foreign-mono')
