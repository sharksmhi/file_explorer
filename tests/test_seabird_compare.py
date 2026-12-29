from unittest.mock import patch

from file_explorer.seabird import compare


def compare_names(parameters, sensors):
    with patch.object(compare, 'DatCnvPSAfile') as datcnv, patch.object(compare, 'XmlconFile') as xmlcon:
        datcnv.return_value.get_parameter_info.return_value = [{'name': name} for name in parameters]
        xmlcon.return_value.sensor_info = [{'name': name} for name in sensors]
        return compare.get_datcnv_and_xmlcon_pars_mismatch()


def test_elapsed_time_does_not_require_a_sensor():
    parameters = ['Temperature', 'Time, Elapsed [seconds]', 'Scan Count', 'Pump Status', 'Descent Rate [m/s]']
    assert compare_names(parameters, ['Temperature', 'NotInUse']) == {}


def test_elapsed_time_does_not_hide_sensor_mismatches():
    result = compare_names(['Time, Elapsed [seconds]', 'Pressure'], ['Temperature'])
    assert result == {'not_in_datcnv': ['Temperature'], 'not_in_xmlcon': ['Pressure']}
