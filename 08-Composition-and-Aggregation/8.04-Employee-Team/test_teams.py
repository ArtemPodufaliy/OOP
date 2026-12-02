
import unittest
from teams import Employee, Team


class TestTeams(unittest.TestCase):
    def test_add_updates_both_sides(self):
        employee = Employee("Олена", 20000)
        team = Team("Розробка")

        team.add_member(employee)

        self.assertIn(employee, team.members)
        self.assertIn(team, employee.teams)

    def test_employee_in_many_teams(self):
        employee = Employee("Іван", 15000)
        first = Team("A")
        second = Team("B")

        first.add_member(employee)
        second.add_member(employee)

        self.assertEqual(len(employee.teams), 2)

    def test_remove_updates_both_sides(self):
        employee = Employee("Олена", 20000)
        team = Team("Розробка")

        team.add_member(employee)
        team.remove_member(employee)

        self.assertNotIn(team, employee.teams)

    def test_total_salary_and_duplicate(self):
        employee = Employee("Іван", 10000)
        team = Team("A")

        team.add_member(employee)
        team.add_member(employee)

        self.assertEqual(team.total_salary(), 10000)


if __name__ == "__main__":
    unittest.main()
