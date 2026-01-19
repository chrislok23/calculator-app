import pytest
from playwright.sync_api import Page, expect


BASE_URL = "http://localhost:5000"


@pytest.fixture(autouse=True)
def setup(page: Page):
    """Navigate to the calculator before each test."""
    page.goto(BASE_URL)
    yield


def click_button(page: Page, value: str):
    """Helper to click a calculator button by its displayed text or value."""
    button_map = {
        '/': '÷',
        '*': '×',
        'C': 'C',
        '=': '=',
    }
    display_text = button_map.get(value, value)
    page.click(f"button:has-text('{display_text}')")


def get_display(page: Page) -> str:
    """Get the current display value."""
    return page.locator("#display").inner_text()


class TestCalculatorDisplay:
    """Tests for display functionality."""

    def test_initial_display(self, page: Page):
        """Display should show 0 on load."""
        expect(page.locator("#display")).to_have_text("0")

    def test_number_input(self, page: Page):
        """Clicking numbers should update display."""
        click_button(page, "5")
        expect(page.locator("#display")).to_have_text("5")

    def test_multiple_numbers(self, page: Page):
        """Multiple number clicks should concatenate."""
        click_button(page, "1")
        click_button(page, "2")
        click_button(page, "3")
        expect(page.locator("#display")).to_have_text("123")


class TestBasicOperations:
    """Tests for basic calculator operations."""

    def test_addition(self, page: Page):
        """Test 5 + 3 = 8."""
        click_button(page, "5")
        click_button(page, "+")
        click_button(page, "3")
        click_button(page, "=")
        expect(page.locator("#display")).to_have_text("8")

    def test_subtraction(self, page: Page):
        """Test 9 - 4 = 5."""
        click_button(page, "9")
        click_button(page, "-")
        click_button(page, "4")
        click_button(page, "=")
        expect(page.locator("#display")).to_have_text("5")

    def test_multiplication(self, page: Page):
        """Test 6 * 7 = 42."""
        click_button(page, "6")
        click_button(page, "*")
        click_button(page, "7")
        click_button(page, "=")
        expect(page.locator("#display")).to_have_text("42")

    def test_division(self, page: Page):
        """Test 8 / 2 = 4."""
        click_button(page, "8")
        click_button(page, "/")
        click_button(page, "2")
        click_button(page, "=")
        expect(page.locator("#display")).to_have_text("4")


class TestClearButton:
    """Tests for clear functionality."""

    def test_clear_resets_display(self, page: Page):
        """Clear should reset display to 0."""
        click_button(page, "5")
        click_button(page, "5")
        click_button(page, "C")
        expect(page.locator("#display")).to_have_text("0")

    def test_clear_after_operation(self, page: Page):
        """Clear should reset after performing an operation."""
        click_button(page, "5")
        click_button(page, "+")
        click_button(page, "3")
        click_button(page, "=")
        click_button(page, "C")
        expect(page.locator("#display")).to_have_text("0")


class TestDecimalNumbers:
    """Tests for decimal number handling."""

    def test_decimal_input(self, page: Page):
        """Test entering decimal numbers."""
        click_button(page, "3")
        click_button(page, ".")
        click_button(page, "1")
        click_button(page, "4")
        expect(page.locator("#display")).to_have_text("3.14")

    def test_decimal_addition(self, page: Page):
        """Test adding decimal numbers."""
        click_button(page, "1")
        click_button(page, ".")
        click_button(page, "5")
        click_button(page, "+")
        click_button(page, "2")
        click_button(page, ".")
        click_button(page, "5")
        click_button(page, "=")
        expect(page.locator("#display")).to_have_text("4")


class TestChainedOperations:
    """Tests for chained operations."""

    def test_chained_addition(self, page: Page):
        """Test 2 + 3 + 4 = 9."""
        click_button(page, "2")
        click_button(page, "+")
        click_button(page, "3")
        click_button(page, "+")
        click_button(page, "4")
        click_button(page, "=")
        expect(page.locator("#display")).to_have_text("9")

    def test_mixed_operations(self, page: Page):
        """Test 5 + 3 * 2 (should be 16 due to left-to-right evaluation)."""
        click_button(page, "5")
        click_button(page, "+")
        click_button(page, "3")
        click_button(page, "*")
        click_button(page, "2")
        click_button(page, "=")
        expect(page.locator("#display")).to_have_text("16")


class TestEdgeCases:
    """Tests for edge cases."""

    def test_division_by_zero(self, page: Page):
        """Test division by zero shows error."""
        click_button(page, "5")
        click_button(page, "/")
        click_button(page, "0")
        click_button(page, "=")
        expect(page.locator("#display")).to_have_text("Error")

    def test_multiple_decimal_points(self, page: Page):
        """Should not allow multiple decimal points."""
        click_button(page, "3")
        click_button(page, ".")
        click_button(page, ".")
        click_button(page, "1")
        expect(page.locator("#display")).to_have_text("3.1")
