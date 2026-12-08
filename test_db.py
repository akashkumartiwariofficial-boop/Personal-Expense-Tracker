import unittest
import tempfile
from pathlib import Path
import db

class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.old = db.DB_PATH
        db.DB_PATH = Path(self.tmp.name) / "test.db"
        db.init_db()
    def tearDown(self):
        db.DB_PATH = self.old
        self.tmp.cleanup()
    def test_add_and_list_transaction(self):
        txid = db.add_transaction("2026-11-22","Expense",125,"Food","UPI","Lunch")
        rows = db.list_transactions()
        self.assertEqual(rows[0]["id"],txid)
        self.assertEqual(rows[0]["category"],"Food")
    def test_income_and_expense_types_saved(self):
        db.add_transaction("2026-11-22","Income",1000,"Other")
        self.assertEqual(db.list_transactions()[0]["transaction_type"],"Income")
    def test_reject_invalid_type(self):
        with self.assertRaises(ValueError): db.add_transaction("2026-11-22","Transfer",20,"Other")
    def test_reject_zero_amount(self):
        with self.assertRaises(ValueError): db.add_transaction("2026-11-22","Expense",0,"Food")
    def test_update_transaction(self):
        txid=db.add_transaction("2026-11-22","Expense",100,"Food")
        db.update_transaction(txid,"2026-11-21","Expense",150,"Travel","Cash","Cab")
        self.assertEqual(db.list_transactions()[0]["amount"],150)
    def test_delete_transaction(self):
        txid=db.add_transaction("2026-11-22","Expense",100,"Food")
        db.delete_transaction(txid)
        self.assertEqual(db.list_transactions(),[])
    def test_save_budget(self):
        db.save_budget("2026-11","Food",3000)
        self.assertEqual(db.list_budgets("2026-11")[0]["amount"],3000)
    def test_budget_upsert(self):
        db.save_budget("2026-11","Food",3000)
        db.save_budget("2026-11","Food",4000)
        self.assertEqual(len(db.list_budgets("2026-11")),1)
        self.assertEqual(db.list_budgets("2026-11")[0]["amount"],4000)
    def test_reject_invalid_budget(self):
        with self.assertRaises(ValueError): db.save_budget("2026-11","Food",0)
    def test_delete_budget(self):
        db.save_budget("2026-11","Food",3000)
        bid=db.list_budgets("2026-11")[0]["id"]
        db.delete_budget(bid)
        self.assertEqual(db.list_budgets("2026-11"),[])
    def test_month_filter(self):
        db.save_budget("2026-11","Food",3000)
        db.save_budget("2026-12","Travel",2000)
        self.assertEqual(len(db.list_budgets("2026-11")),1)
    def test_persistence_after_reopen(self):
        db.add_transaction("2026-11-22","Income",5000,"Salary")
        db.init_db()
        self.assertEqual(len(db.list_transactions()),1)

if __name__ == "__main__":
    unittest.main()
