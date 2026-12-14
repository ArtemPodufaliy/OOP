from project.task_8_4.employee import Employee
from project.task_8_4.team import Team


def test_add_member_updates_both_sides():
    employee = Employee("Ivan", 1000)
    team = Team("A")

    team.add_member(employee)

    assert team.members == (employee,)
    assert employee.teams == (team,)


def test_remove_member_updates_both_sides():
    employee = Employee("Ivan", 1000)
    team = Team("A")
    team.add_member(employee)

    team.remove_member(employee)

    assert team.members == ()
    assert employee.teams == ()


def test_total_salary_without_duplicates():
    employee = Employee("Ivan", 1000)
    team = Team("A")
    team.add_member(employee)
    team.add_member(employee)
    team.add_member(Employee("Olena", 2000))

    assert team.total_salary() == 3000
