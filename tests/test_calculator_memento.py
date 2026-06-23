from decimal import Decimal

from app.calculation import Calculation
from app.calculator_memento import CalculatorMemento


def test_memento_creation():
    calc = Calculation("Addition", Decimal("2"), Decimal("3"))
    memento = CalculatorMemento(history=[calc])

    assert len(memento.history) == 1
    assert memento.history[0].result == Decimal("5")
    assert memento.timestamp is not None


def test_memento_to_dict_with_history():
    calc = Calculation("Addition", Decimal("2"), Decimal("3"))
    memento = CalculatorMemento(history=[calc])

    data = memento.to_dict()

    assert data["history"][0]["operation"] == "Addition"
    assert data["history"][0]["operand1"] == "2"
    assert data["history"][0]["operand2"] == "3"
    assert data["history"][0]["result"] == "5"
    assert "timestamp" in data


def test_memento_from_dict_with_history():
    calc = Calculation("Addition", Decimal("2"), Decimal("3"))
    original = CalculatorMemento(history=[calc])
    data = original.to_dict()

    restored = CalculatorMemento.from_dict(data)

    assert len(restored.history) == 1
    assert restored.history[0].operation == "Addition"
    assert restored.history[0].operand1 == Decimal("2")
    assert restored.history[0].operand2 == Decimal("3")
    assert restored.history[0].result == Decimal("5")
    assert restored.timestamp is not None