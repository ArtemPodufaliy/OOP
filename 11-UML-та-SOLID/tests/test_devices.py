from project.task_11_7.interfaces import FaxSender, Scanner
from project.task_11_7.multi_function import MultiFunction
from project.task_11_7.old_printer import OldPrinter
from project.task_11_7.print_job import run_print_job


def test_both_devices_print():
    for printer in (OldPrinter(), MultiFunction()):
        assert run_print_job(printer, "a") == "Printing: a"


def test_old_printer_has_only_print():
    printer = OldPrinter()

    assert not isinstance(printer, (Scanner, FaxSender))
    assert not hasattr(printer, "scan")


def test_multi_function_scans_and_faxes():
    device = MultiFunction()

    assert device.scan() == "Scanned document"
    assert device.fax("a", "123") == "Fax to 123: a"
