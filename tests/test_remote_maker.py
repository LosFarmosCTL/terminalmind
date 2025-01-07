from dataclasses import asdict

import pytest
import requests
from requests_mock.mocker import Mocker

from terminalmind.board.board import BoardRow
from terminalmind.board.pin import Pin
from terminalmind.codemaker.remotemaker import GameData, RemoteCodeMaker


def test_init_response_parsing(requests_mock: Mocker):
    result = asdict(
        GameData(
            gameid=1234,
            gamerid="test",
            positions=4,
            colors=6,
            value="",
        )
    )

    _ = requests_mock.post("http://127.0.0.1:3000", json=result)

    remote_maker = RemoteCodeMaker("127.0.0.1", 3000, 10, 15, "test")

    assert remote_maker.url == "http://127.0.0.1:3000"
    assert remote_maker.gameid == 1234
    assert remote_maker.gamerid == "test"
    assert remote_maker.positions == 4
    assert remote_maker.colors == 6


def test_init_request_body(requests_mock: Mocker):
    expected_result = asdict(
        GameData(
            gameid=0,
            gamerid="test",
            positions=4,
            colors=6,
            value="",
        )
    )

    mock = requests_mock.post("http://127.0.0.1:3000", json=expected_result)
    _ = RemoteCodeMaker("127.0.0.1", 3000, 4, 6, "test")

    assert mock.last_request is not None
    assert mock.last_request.json() == expected_result


def test_init_request_failure(requests_mock: Mocker):
    _ = requests_mock.post("http://127.0.0.1:3000", exc=requests.ConnectionError)

    with pytest.raises(Exception):
        _ = RemoteCodeMaker("127.0.0.1", 3000, 4, 6, "test")


def test_init_from_game_data():
    maker = RemoteCodeMaker("127.0.0.1", 3000, 4, 6, "test", 1234)

    assert maker.url == "http://127.0.0.1:3000"
    assert maker.gameid == 1234
    assert maker.gamerid == "test"
    assert maker.positions == 4
    assert maker.colors == 6


def test_feedback_response_parsing(requests_mock: Mocker):
    result = asdict(
        GameData(
            gameid=1234,
            gamerid="test",
            positions=4,
            colors=6,
            value="",
        )
    )

    _ = requests_mock.post("http://127.0.0.1:3000", json=result)

    remote_maker = RemoteCodeMaker("127.0.0.1", 3000, 4, 6, "test")

    result = asdict(
        GameData(
            gameid=1234,
            gamerid="test",
            positions=4,
            colors=6,
            value="778",
        )
    )

    _ = requests_mock.post("http://127.0.0.1:3000", json=result)

    row = BoardRow([Pin.RED, Pin.GREEN, Pin.BLUE, Pin.RED])
    feedback = remote_maker.get_feedback(row)

    assert feedback.pins == [Pin.WHITE, Pin.WHITE, Pin.BLACK]


def test_feedback_request_body(requests_mock: Mocker):
    result = asdict(
        GameData(
            gameid=1234,
            gamerid="test",
            positions=4,
            colors=6,
            value="",
        )
    )

    mock = requests_mock.post("http://127.0.0.1:3000", json=result)

    remote_maker = RemoteCodeMaker("127.0.0.1", 3000, 4, 6, "test")

    row = BoardRow([Pin.RED, Pin.GREEN, Pin.BLUE, Pin.RED])

    expected_result = asdict(
        GameData(
            gameid=1234,
            gamerid="test",
            positions=4,
            colors=6,
            value="1241",
        )
    )

    _ = remote_maker.get_feedback(row)

    assert mock.last_request is not None
    assert mock.last_request.json() == expected_result


def test_feedback_request_failure(requests_mock: Mocker):
    result = asdict(
        GameData(
            gameid=1234,
            gamerid="test",
            positions=4,
            colors=6,
            value="",
        )
    )

    _ = requests_mock.post("http://127.0.0.1:3000", json=result)
    remote_maker = RemoteCodeMaker("127.0.0.1", 3000, 4, 6, "test")

    _ = requests_mock.post("http://127.0.0.1:3000", exc=requests.ConnectionError)

    with pytest.raises(Exception):
        _ = remote_maker.get_feedback(BoardRow([]))
