import pytest

from src.manager import Manager
from src.models import ApartmentSettlement, Parameters


def test_apartment_events_report():
    manager = Manager(Parameters())
    manager.load_additional_data()
    assert len(manager.apartment_events) == 3

    # w danych żadne zdarzenie nie jest jeszcze rozwiązane
    unsolved = manager.generate_apartment_events_report('apart-polanka')
    assert len(unsolved) == 3

    manager.apartment_events[0].solved = True
    assert len(manager.generate_apartment_events_report('apart-polanka')) == 2
    assert len(manager.generate_apartment_events_report('apart-polanka', only_unsolved=False)) == 3
    assert manager.generate_apartment_events_report('apart-polanka')[0].description == \
        'Uszkodzony zamek w drzwiach pokoju'


def test_apartment_events_report_for_nonexistent_apartment():
    manager = Manager(Parameters())
    manager.load_additional_data()
    with pytest.raises(ValueError):
        manager.generate_apartment_events_report('apart-nie-istnieje')