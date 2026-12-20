import mailbox
import tempfile
import unittest
from email import message_from_bytes
from email.message import EmailMessage
from pathlib import Path

from mbox2eml.main import convert


class ExportTests(unittest.TestCase):
    def test_colliding_messages_and_existing_files_survive(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "in.mbox"
            box = mailbox.mbox(str(source))
            try:
                for subject in ("first", "second", "third"):
                    msg = EmailMessage()
                    msg["Date"] = "Mon, 01 Jan 2024 12:00:00 +0000"
                    msg["From"] = "from@example.org"
                    msg["To"] = "to@example.org"
                    msg["Subject"] = subject
                    msg.set_content(subject)
                    box.add(msg)
            finally:
                box.close()

            out = Path(tmp) / "out"
            out.mkdir()
            existing = out / "2024-01-01.eml"
            existing.write_bytes(b"preserve me")
            numbered = out / "2024-01-_2.eml"
            numbered.write_bytes(b"also keep")
            self.assertEqual(convert(str(source), str(out), max_length=10), 3)
            self.assertEqual(existing.read_bytes(), b"preserve me")
            self.assertEqual(numbered.read_bytes(), b"also keep")
            exported = set(out.glob("*.eml")) - {existing, numbered}
            self.assertTrue(all(len(path.stem) <= 10 for path in exported))
            self.assertCountEqual(
                [message_from_bytes(path.read_bytes())["Subject"] for path in exported],
                ["first", "second", "third"],
            )
