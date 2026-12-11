"""Fast local checks for extraction and the business-model inputs."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from intelligence import anomalies, contract_fields, forecast, invoice_fields, read_document
from store import connect, initialise


class FinGuardMethods(unittest.TestCase):
    def test_digital_invoice_and_arithmetic(self):
        file=ROOT/"samples/meridian-invoice.pdf"
        text,method,mime=read_document(file.read_bytes(),file.name)
        item=invoice_fields(text)
        self.assertEqual((method,mime),("Digital PDF text","application/pdf"))
        self.assertEqual(item["number"],"FG-2401")
        self.assertEqual(item["total"],118800)
        self.assertEqual(sum(line["amount"] for line in item["lines"]),item["subtotal"])

    def test_invalid_file_and_contract_evidence(self):
        with self.assertRaises(ValueError):
            read_document(b"<html>", "invoice.pdf")
        file=ROOT/"samples/supplier-agreement.pdf"
        text,_,_=read_document(file.read_bytes(),file.name)
        item=contract_fields(text)
        self.assertEqual(item["expires"],"2026-12-28")
        self.assertTrue(any("unlimited liability" in item["passage"] for item in item["findings"]))

    def test_forecast_and_anomaly_evaluation_splits(self):
        with tempfile.TemporaryDirectory() as folder, patch.dict("os.environ",{"FG_DATABASE":str(Path(folder)/"test.sqlite3")}):
            initialise()
            db=connect()
            try:
                model=forecast(db,3)
                self.assertEqual((len(model["history"]),model["holdout"],len(model["operating"])),(36,6,3))
                results=anomalies(db)
                self.assertEqual(results["train"],90)
                self.assertEqual(results["tp"]+results["fp"]+results["tn"]+results["fn"],36)
                self.assertEqual(results["tp"]+results["fn"],11)
            finally:
                db.close()


class OfflineScanTest(unittest.TestCase):
    @unittest.skipUnless((Path(__file__).resolve().parents[1] / "ocr-runtime/node_modules/tesseract.js").is_dir(),
                         "Optional offline OCR runtime is not installed")
    def test_scanned_invoice_reads_expected_fields(self):
        from unittest.mock import patch
        from intelligence import read_document
        scan = Path(__file__).resolve().parents[1] / "samples/meridian-scan.png"
        with patch("ocr.extract", side_effect=ImportError("Native binding unavailable")):
            text, engine, content_type = read_document(scan.read_bytes(), scan.name)
        self.assertEqual(engine, "Tesseract.js OCR (offline)")
        self.assertEqual(content_type, "image/png")
        for value in ("FG-2401", "PO4401", "1188.00"):
            self.assertIn(value,text)

if __name__=="__main__":
    unittest.main()
