from models import Report, Document, VersionMixin

def main():
    report = Report("DOC001", "Annual Report")

    print(report.to_dict())

    print([cls.__name__ for cls in Report.mro()])
    print(issubclass(Report, Document))
    print(isinstance(report, VersionMixin))


if __name__ == "__main__":
    main()