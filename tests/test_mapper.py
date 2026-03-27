import dateparser
import pytest

from fetchlet.mapper import ListMapper, ObjectMapper


def test_object_mapper_simple_mappings():
    mapper = ObjectMapper(
        {
            "age": int,
            "dob": dateparser.parse,
        }
    )
    result = mapper({"age": "42", "name": "Alice", "dob": "1990-01-01"})

    assert result == {"age": 42, "name": "Alice", "dob": dateparser.parse("1990-01-01")}


def test_object_mapper_no_mappings():
    mapper = ObjectMapper({})
    result = mapper({"age": "42", "name": "Alice", "dob": "1990-01-01"})

    assert result == {"age": "42", "name": "Alice", "dob": "1990-01-01"}


def test_object_mapper_throws_on_conversion_failure():
    mapper = ObjectMapper(
        {
            "age": int,
        }
    )

    with pytest.raises(Exception):
        mapper({"age": "not_a_number"})


def test_object_mapper_nested_mappings():
    mapper = ObjectMapper(
        {
            "user": ObjectMapper(
                {
                    "name": lambda x: x.upper(),
                    "age": int,
                }
            )
        }
    )
    result = mapper({"user": {"name": "Alice", "age": "42"}, "status": "active"})

    assert result == {"user": {"name": "ALICE", "age": 42}, "status": "active"}


def test_list_mapper_with_empty_list():
    list_mapper = ListMapper(lambda x: int(x))

    result = list_mapper([])

    assert result == []


def test_list_mapper_with_simple_mapper():
    list_mapper = ListMapper(lambda x: int(x))

    result = list_mapper(["1", "2", "3"])

    assert result == [1, 2, 3]


def test_list_mapper_with_object_mapper():
    item_mapper = ObjectMapper(
        {
            "age": int,
            "dob": dateparser.parse,
        }
    )
    list_mapper = ListMapper(item_mapper)

    result = list_mapper(
        [
            {"age": "42", "name": "Alice", "dob": "1990-01-01"},
            {"age": "30", "name": "Bob", "dob": "1992-05-15"},
        ]
    )

    assert result == [
        {"age": 42, "name": "Alice", "dob": dateparser.parse("1990-01-01")},
        {"age": 30, "name": "Bob", "dob": dateparser.parse("1992-05-15")},
    ]
