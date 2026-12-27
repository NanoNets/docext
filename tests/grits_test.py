from __future__ import annotations

import unittest

import pandas as pd

from docext.benchmark.metrics.grits import grits_from_df


class TableContentTest(unittest.TestCase):
    def test_unrelated_tables_get_no_credit_for_matching_row_numbers(self):
        expected = pd.DataFrame({"A": ["x"]})
        predicted = pd.DataFrame({"B": ["y"]})
        self.assertEqual(grits_from_df(expected, predicted), 0.0)

    def test_empty_prediction_gets_no_credit_for_the_corner_header(self):
        expected = pd.DataFrame({"A": ["x"]})
        self.assertEqual(grits_from_df(expected, pd.DataFrame()), 0.0)

    def test_concatenating_predictions_does_not_change_the_score(self):
        expected = pd.DataFrame({"A": ["x", "y"]})
        predicted = pd.concat([pd.DataFrame({"A": [v]}) for v in ("x", "y")])
        self.assertEqual(grits_from_df(expected, predicted), 1.0)

    def test_real_index_column_and_its_header_are_scored(self):
        expected = pd.DataFrame({"index": ["A"]})
        predicted = pd.DataFrame({"index": ["B"]})
        self.assertEqual(grits_from_df(expected, predicted), 0.5)
