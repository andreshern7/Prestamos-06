from app.cli import main


def test_main_tresDiasDeRetraso_imprimeLaMulta(capsys):
    # Act
    codigo = main(["2026-11-25", "2026-11-28"])
    # Assert
    assert codigo == 0
    assert capsys.readouterr().out.strip() == "Multa: $6.000"
