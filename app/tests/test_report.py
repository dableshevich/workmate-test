# ruff: noqa

import pytest

from csv_parse import CSVFile


@pytest.fixture
def csv_file(request):
    return CSVFile(request.param)


@pytest.mark.parametrize(
    "csv_file, result",
    [
        (["app/files/employees1.csv"], 7),
        (["app/files/employees2.csv"], 6),
        (["app/files/employees1.csv", "app/files/employees2.csv"], 8),
    ],
    indirect=["csv_file"],
)
def test_equals_report_success(csv_file, result):
    csv_file.report()

    assert len(csv_file.performance) == result
