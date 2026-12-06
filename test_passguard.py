import passguard
from unittest.mock import Mock, patch


def test_check_length_weak():
    assert passguard.check_length("abc") == 0


def test_check_length_medium():
    assert passguard.check_length("abcdefgh") == 1


def test_check_length_strong():
    assert passguard.check_length("abcdefghijkl") == 2


def test_check_lowercase():
    assert passguard.check_lowercase("Hello") is True


def test_check_uppercase():
    assert passguard.check_uppercase("Hello") is True


def test_check_digit():
    assert passguard.check_digit("Hello123") is True


def test_check_symbol():
    assert passguard.check_symbol("Hello!") is True


def test_contains_year():
    assert passguard.contains_year("Password2024!") is True


def test_keyboard_sequence():
    assert passguard.contains_keyboard_sequence("HelloQwerty!") is True


def test_repeated_characters():
    assert passguard.contains_repeated_characters("Hello1111") is True


def test_common_password():
    assert passguard.is_common_password("password", {"password"}) is True


def test_entropy():
    assert passguard.calculate_entropy("Hello123!") > 0


def test_weak_password_score():
    assert passguard.calculate_score("abc", set()) <= 2


def test_medium_password_score():
    assert passguard.get_strength(
        passguard.calculate_score("Abcdef12", set())
    ) == "Medium"


def test_strong_password_score():
    assert passguard.get_strength(
        passguard.calculate_score("Abcdefgh123!XYZ", set())
    ) == "Strong"


def test_password_with_year_loses_score():
    normal_score = passguard.calculate_score("Abcdefgh567!", set())
    year_score = passguard.calculate_score("Abcdefgh2024!", set())

    assert year_score < normal_score


def test_password2024_contains_common_word():
    assert passguard.contains_common_word(
        "Password2024!", {"password"}
    ) is True


def test_password2024_contains_year():
    assert passguard.contains_year("Password2024!") is True


def test_check_password_breach_found():
    response = Mock()
    response.text = "1E4C9B93F3F0682250B6CF8331B7EE68FD8:42\n"

    with patch("passguard.requests.get", return_value=response) as mock_get:
        result = passguard.check_password_breach("password")

    assert result == 42

    mock_get.assert_called_once_with(
        "https://api.pwnedpasswords.com/range/5BAA6",
        timeout=10
    )


def test_check_password_breach_not_found():
    response = Mock()
    response.text = "0" * 35 + ":7\n"

    with patch("passguard.requests.get", return_value=response):
        result = passguard.check_password_breach("password")

    assert result == 0


def test_check_password_breach_timeout():
    with patch(
        "passguard.requests.get",
        side_effect=passguard.requests.exceptions.Timeout
    ):
        result = passguard.check_password_breach("password")

    assert result is None


def test_check_password_breach_connection_error():
    with patch(
            "passguard.requests.get",
            side_effect=passguard.requests.exceptions.ConnectionError
    ):
        result = passguard.check_password_breach("password")

    assert result is None


def test_check_password_breach_http_error():
    response = Mock()

    response.raise_for_status.side_effect = (
        passguard.requests.exceptions.HTTPError
    )

    with patch("passguard.requests.get", return_value=response):
        result = passguard.check_password_breach("password")

    assert result is None