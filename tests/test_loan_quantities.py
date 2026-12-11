import unittest

from fastapi import HTTPException
from starlette.datastructures import FormData

from app.routers.loans import parse_requested_quantities


class ParseRequestedQuantitiesTests(unittest.TestCase):
    def test_quantity_is_matched_to_selected_item(self):
        form_data = FormData(
            [
                ("quantity_1", "1"),
                ("quantity_2", "1"),
                ("quantity_3", "4"),
            ]
        )

        self.assertEqual(parse_requested_quantities([3], form_data), [(3, 4)])

    def test_rejects_non_positive_quantity(self):
        with self.assertRaises(HTTPException):
            parse_requested_quantities([3], FormData([("quantity_3", "0")]))

    def test_rejects_duplicate_item_ids(self):
        with self.assertRaises(HTTPException):
            parse_requested_quantities(
                [3, 3],
                FormData([("quantity_3", "1")]),
            )


if __name__ == "__main__":
    unittest.main()
