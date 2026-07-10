__version__= "0.0.0"
REPO_NAME = "cnnClassifier"
AUTHOR_USER_NAME = "Sumisumitsrivastava069t"
SRC_REPO = 'cnnClassifier'
AUTHOR_EMAIL = 'sumitsrivastava069@gmail.com'

import setuptools

setuptools.setup(
    name = SRC_REPO,
    version= __version__,
    author = AUTHOR_USER_NAME,
    author_email= AUTHOR_EMAIL,
    description="A Small python project",
    url=f"https://github.com/{AUTHOR_USER_NAME}/{REPO_NAME}",
    project_urls={
        "Bug Tracker": f"https://github.com/{AUTHOR_USER_NAME}/{REPO_NAME}/issues",
    },
    package_dir={"":"src"},
    packages=setuptools.find_packages(where="src")
)