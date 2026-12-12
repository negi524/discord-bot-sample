import pytest

from bot import build_reply


@pytest.mark.parametrize(
    "content, expected",
    [
        ("<@123> こんにちは", "こんにちは"),
        ("<@!123> hello", "hello"),
        ("hello <@123> world", "hello  world"),
        ("<@123>", ""),
        ("<@123>   ", ""),
    ],
)
def test_build_reply(content: str, expected: str) -> None:
    assert build_reply(content) == expected
