from project.task_5_7.duck import Duck


def main():
    print([cls.__name__ for cls in Duck.__mro__])
    print(Duck().move())


if __name__ == "__main__":
    main()
