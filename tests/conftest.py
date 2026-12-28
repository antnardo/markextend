import pytest

from markextend import Renderer, Theme


@pytest.fixture(scope="session")
def plain():
    return Renderer()


@pytest.fixture(scope="session")
def bootstrap():
    return Renderer(Theme("mx-", bootstrap=True))
