from pprint import pprint


file1 = {
    "name": "report.pdf",
    "size": 2500000,
    "extension": ".pdf",
    "is_directory": False
}

file2 = {
    "name": "photo.jpg",
    "size": 1500000,
    "extension": ".jpg",
    "is_directory": False
}

file3 = {
    "name": "Documents",
    "size": 0,
    "extension": None,
    "is_directory": True
}

files = [file1, file2, file3]
print(files)
# pprint(files, sort_dicts=False)
