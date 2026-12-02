from importlib.metadata import version

import securepatch


def test_package_import():
    assert securepatch.__name__ == "securepatch"


def test_package_version():
    assert securepatch.__version__ == version("securepatch") == "0.1.0"


def test_langgraph_available():
    from langgraph.graph import StateGraph

    assert callable(StateGraph)


def test_pydantic_v2_available():
    from pydantic import BaseModel

    class Example(BaseModel):
        value: int

    assert Example.model_validate({"value": "42"}).model_dump() == {"value": 42}
