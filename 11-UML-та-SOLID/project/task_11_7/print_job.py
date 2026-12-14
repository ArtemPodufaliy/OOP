from project.task_11_7.interfaces import Printer


def run_print_job(printer: Printer, document: str) -> str:
    return printer.print(document)
