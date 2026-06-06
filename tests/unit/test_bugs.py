import io
import pytest
from karapace.core.utils import json
from karapace.core.protobuf.location import Location
from karapace.core.protobuf.syntax_reader import SyntaxReader

def test_json_dump_text_mode_bug():
    """
    Test that json.dump works with text-mode file objects.
    """
    buf = io.StringIO()
    data = {"key": "value"}
    json.dump(data, buf)
    buf.seek(0)
    assert buf.read() == '{"key":"value"}'

def test_read_comment_no_newline_at_end_bug():
    """
    Test that read_comment correctly reads the whole comment even if there is no newline at EOF.
    """
    data = "// comment"
    loc = Location("", "test.proto")
    reader = SyntaxReader(data, loc)
    reader.pos = 0
    comment = reader.read_comment()
    assert comment == "comment"

def test_read_numeric_escape_overflow_bug():
    """
    Test that read_numeric_escape restricts overflow in octal escapes.
    """
    data = "400"
    loc = Location("", "test.proto")
    reader = SyntaxReader(data, loc)
    with pytest.raises(ValueError, match="Octal escape sequence out of range: 400"):
        reader.read_numeric_escape(8, 3)
