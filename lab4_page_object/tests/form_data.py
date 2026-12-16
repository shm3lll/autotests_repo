import itertools

import pytest

# корректные данные для всех полей
VALID = {
    "name": "Мария",
    "email": "maria@example.com",
    "phone": "",
    "message": "Здравствуйте, хочу задать вопрос.",
    "consent": True,
}

# некорректные значения отдельных полей
INVALID = {
    "name": "А",
    "email": "maria@example",
    "phone": "12-34",
    "message": "Коротко",
    "consent": False,
}

# ожидаемые тексты ошибок
ERRORS = {
    "name": "Введите имя (от 2 до 50 символов)",
    "email": "Введите корректный email",
    "phone": "Телефон: от 10 до 15 цифр, можно с «+»",
    "message": "Сообщение: от 10 до 500 символов",
    "consent": "Необходимо согласие на обработку данных",
}

SUCCESS_TEXT = "Спасибо, Мария! Ваше сообщение отправлено."
REQUIRED = ["name", "email", "message", "consent"]


def matrix_cases():
    """Матрица принятия решений: все сочетания валидных/невалидных обязательных
    полей при пустом телефоне, плюс два случая с заполненным телефоном."""
    cases = []
    for flags in itertools.product([True, False], repeat=len(REQUIRED)):
        data = dict(VALID)
        bad = set()
        for field, ok in zip(REQUIRED, flags):
            if not ok:
                data[field] = INVALID[field]
                bad.add(field)
        case_id = "".join("V" if ok else "N" for ok in flags) + "-phone-empty"
        cases.append(pytest.param(data, bad, id=case_id))
    cases.append(pytest.param(dict(VALID, phone="+79991234567"), set(), id="VVVV-phone-valid"))
    cases.append(pytest.param(dict(VALID, phone=INVALID["phone"]), {"phone"}, id="VVVV-phone-invalid"))
    return cases
