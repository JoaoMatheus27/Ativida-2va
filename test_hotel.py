import pytest
from hotel import Hotel


def test_reserva_valida():
    hotel = Hotel()

    resultado = hotel.reservar_quarto(101)

    assert resultado is True
    assert hotel.verificar_disponibilidade(101) is False


def test_quarto_ocupado():
    hotel = Hotel()

    hotel.reservar_quarto(101)

    with pytest.raises(ValueError):
        hotel.reservar_quarto(101)


def test_cancelamento_correto():
    hotel = Hotel()

    hotel.reservar_quarto(101)
    hotel.cancelar_reserva(101)

    assert hotel.verificar_disponibilidade(101) is True


def test_cancelamento_de_quarto_nao_reservado():
    hotel = Hotel()

    with pytest.raises(ValueError):
        hotel.cancelar_reserva(101)


def test_verificar_disponibilidade_quarto_livre():
    hotel = Hotel()

    assert hotel.verificar_disponibilidade(202) is True