"""Resource-lifetime checks for the VA evidence generator."""

import csv
import json
import runpy
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]


class EvidenceGeneratorTest(unittest.TestCase):
    def test_input_handles_close_when_csv_iteration_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            config = root / "config.json"
            config.write_text(json.dumps({}), encoding="utf-8")
            (root / "canon.csv").write_text(
                "source,target,edge_type,origin\nPMID:1,mek:x,EVIDENCE_LINK,old\n",
                encoding="utf-8",
            )
            (root / "matrix.csv").write_text("claim\niddia:2091\n", encoding="utf-8")
            with patch.object(sys, "argv", ["va_generic_gen.py", str(config)]):
                module = runpy.run_path(str(ROOT / "scratch" / "va_generic_gen.py"))
            main = module["main"]
            main.__globals__["C"] = root
            main.__globals__["cfg"] = {
                "turn": "test", "node": "mek:x", "inputCanon": "canon.csv",
                "recordsFile": "records.csv", "records": [], "edges": [],
                "outCanon": "out.csv", "inputMatrix": "matrix.csv",
            }
            real_reader = csv.DictReader
            real_open = Path.open
            for failure_index, input_name in enumerate(("canon.csv", "matrix.csv"), 1):
                handles = []
                calls = 0

                def tracking_open(path, *args, **kwargs):
                    handle = real_open(path, *args, **kwargs)
                    if path.name == input_name:
                        handles.append(handle)
                    return handle

                def failing_reader(handle, *args, **kwargs):
                    nonlocal calls
                    calls += 1
                    if calls == failure_index:
                        class BrokenRows:
                            def __iter__(self):
                                raise ValueError("invalid CSV")
                        return BrokenRows()
                    return real_reader(handle, *args, **kwargs)

                with self.subTest(input=input_name), patch.object(Path, "open", tracking_open), \
                        patch.object(csv, "DictReader", failing_reader):
                    try:
                        with self.assertRaisesRegex(ValueError, "invalid CSV"):
                            main()
                        self.assertEqual(len(handles), 1)
                        self.assertTrue(handles[0].closed)
                    finally:
                        for handle in handles:
                            handle.close()


if __name__ == "__main__":
    unittest.main()
