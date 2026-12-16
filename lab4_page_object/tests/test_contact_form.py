import pytest

from form_data import ERRORS, REQUIRED, SUCCESS_TEXT, VALID, matrix_cases


def submit(page, **overrides):
    page.fill_form(**dict(VALID, **overrides))
    page.submit()


def test_positive_valid_form_is_sent(contact_page):
    submit(contact_page)
    assert contact_page.get_success_text() == SUCCESS_TEXT
    assert contact_page.visible_errors() == {}


def test_negative_empty_required_name(contact_page):
    submit(contact_page, name="")
    assert contact_page.visible_errors() == {"name": ERRORS["name"]}
    assert not contact_page.is_success_visible()


def test_negative_all_required_fields_empty(contact_page):
    contact_page.submit()
    errors = contact_page.visible_errors()
    assert set(errors) == set(REQUIRED)
    assert not contact_page.is_success_visible()


@pytest.mark.parametrize("data, bad_fields", matrix_cases())
def test_decision_matrix(contact_page, data, bad_fields):
    contact_page.fill_form(**data)
    contact_page.submit()
    errors = contact_page.visible_errors()
    assert set(errors) == bad_fields
    for field in bad_fields:
        assert errors[field] == ERRORS[field]
    assert contact_page.is_success_visible() == (not bad_fields)


@pytest.mark.parametrize("field, length, is_valid", [
    ("name", 1, False), ("name", 2, True), ("name", 50, True), ("name", 51, False),
    ("message", 9, False), ("message", 10, True), ("message", 500, True), ("message", 501, False),
])
def test_boundary_lengths(contact_page, field, length, is_valid):
    submit(contact_page, **{field: "а" * length})
    assert (field not in contact_page.visible_errors()) == is_valid
