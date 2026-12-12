"""Ordinary service integration smoke tests; local dependencies only."""
import unittest
from order_processing.models import Line, Order
from order_processing.api import quote, order_detail
from order_processing.capacity import schedule_delivery
from order_processing.inventory import reserve
from order_processing.limits import validate_batch
from order_processing.workflow import mark_packed
from order_processing.enrichment import enrich_lines
from order_processing.formatting import format_cents
from order_processing.legacy_adapter import order_reference
from order_processing.diagnostics import event_tags

class Scheduler:
    def reserve(self, zone, window_seconds):
        return "slot-" + zone

class Rates:
    def snapshot_rates(self):
        return {"BOOK": 25, "PEN": 10}

class OrderServiceTests(unittest.TestCase):
    def test_quote_without_promotion(self):
        self.assertEqual(quote([Line("BOOK", 2, 1200)], 0, 300, 500),
                         {"total_cents": 2820, "display_total": "28.20"})
    def test_public_identifiers(self):
        order=Order("O1", "C1", 2820, 1400, status="paid")
        self.assertEqual(order_detail(order)["order_id"], "O1")
        self.assertEqual(order_reference("O1"), "ORD-O1")
    def test_paid_fulfillment(self):
        self.assertEqual(mark_packed(Order("O1","C1",2000,1000,status="paid")).status,"packed")
    def test_available_inventory(self):
        self.assertEqual(reserve(10, 2),8)
    def test_normal_batch(self):
        self.assertEqual(validate_batch(3),3)
    def test_capacity_adapter(self):
        self.assertEqual(schedule_delivery("north",30,Scheduler()),"slot-north")
    def test_enrichment_payload(self):
        self.assertEqual(enrich_lines([Line("BOOK",1,1200)],Rates()),
                         [{"sku":"BOOK","quantity":1,"rate_cents":25}])
    def test_formatting(self):
        self.assertEqual([format_cents(x) for x in [0,1,-1,12345]],
                         ["0.00","0.01","-0.01","123.45"])
    def test_diagnostic_projection(self):
        self.assertEqual(event_tags({"kind":"order","stage":"quote","private":"omit"}),
                         {"kind":"order","stage":"quote"})
        self.assertEqual(event_tags({}),{})


class QuotationBoundaryTests(unittest.TestCase):
    def test_discounted_quote(self):
        self.assertEqual(quote([Line("BOOK",2,5000)],1000,500,800)["total_cents"],10220)
    def test_customer_projection(self):
        result=order_detail(Order("O1","C1",1000,700))
        self.assertEqual(set(result),{"order_id","customer_id","total_cents","status"})
