from app.security.passwords import hash_password, verify_password


def test_password_hash_is_not_plaintext():
    password = "ExamplePassword124!"

    hashed = hash_password(password)

    assert hashed != password


def test_verify_correct_password():
    password = "ExamplePassword123!"

    hashed = hash_password(password)

    assert verify_password(password, hashed) is True


def test_verify_incorrect_password():
    hashed = hash_password("ExamplePassword123!")

    assert verify_password("WrongPassword123!", hashed) is False


def test_identical_passwords_have_different_hashes():
    password = "ExamplePassword123!"

    first_hash = hash_password(password)
    second_hash = hash_password(password)

    assert first_hash != second_hash

    assert verify_password(password, first_hash)
    assert verify_password(password, second_hash)