import pytest
from database_helper_functions import database_conn_string
from unittest.mock import patch


class TestDatabaseConnString:

    @patch("database_helper_functions.pyodbc.drivers")
    def test_valid_connection_string(self, mock_drivers):
        """Test connection string generation with a valid driver."""

        mock_drivers.return_value = [
            "ODBC Driver 18 for SQL Server"
        ]

        result = database_conn_string(
            database_name="TestDB",
            database_server="localhost"
        )

        expected = (
            "DRIVER={ODBC Driver 18 for SQL Server};"
            "SERVER=localhost;"
            "DATABASE=TestDB;"
            "Trusted_Connection=yes;"
            "TrustServerCertificate=yes;"
        )

        assert result == expected


    @patch("database_helper_functions.pyodbc.drivers")
    def test_selects_highest_sorted_driver(self, mock_drivers):
        """Test that the highest reverse-sorted driver is selected."""
        mock_drivers.return_value = [
            "ODBC Driver 17 for SQL Server",
            "ODBC Driver 18 for SQL Server"
        ]

        result = database_conn_string("TestDB", "localhost")

        assert "DRIVER={ODBC Driver 18 for SQL Server};" in result


    @patch("database_helper_functions.pyodbc.drivers")
    def test_strips_whitespace_from_inputs(self, mock_drivers):
        """Test that leading and trailing whitespace is removed."""
        mock_drivers.return_value = ["ODBC Driver 18 for SQL Server"]

        result = database_conn_string(
            database_name=" TestDB ",
            database_server=" localhost "
        )

        assert "SERVER=localhost;" in result
        assert "DATABASE=TestDB;" in result


    @pytest.mark.parametrize(
        "database_name",
        ["", " ", "   ", None]
    )
    def test_invalid_database_name(self, database_name):
        """Test that invalid database names raise ValueError."""
        with pytest.raises(
            ValueError,
            match="Database name is required"
        ):
            database_conn_string(database_name, "localhost")


    @pytest.mark.parametrize(
        "database_server",
        ["", " ", "   ", None]
    )
    def test_invalid_database_server(self, database_server):
        """Test that invalid database servers raise ValueError."""
        with pytest.raises(
            ValueError,
            match="Database server is required"
        ):
            database_conn_string("TestDB", database_server)



if __name__ == "__main__":
	test = TestDatabaseConnString()

	test.test_valid_connection_string()
	test.test_selects_highest_sorted_driver()
	test.test_strips_whitespace_from_inputs()
	test.test_invalid_database_name("")
	test.test_invalid_database_server("")