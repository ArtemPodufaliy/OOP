from project.task_11_4.formatters import Formatter
from project.task_11_4.report_data import ReportData
from project.task_11_4.savers import Saver


def export_report(data: ReportData, formatter: Formatter, saver: Saver):
    saver.save(formatter.format(data))
