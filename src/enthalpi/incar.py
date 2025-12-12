from pathlib import Path
from jinja2 import Environment, PackageLoader, select_autoescape


class IncarTemplate:
    def __init__(self):
        pass

    @property
    def template(self):
        pass

    @staticmethod
    def write_default_template()
        env = Environment(
            loader=PackageLoader("enthalpi"),
            autoescape=select_autoescape(),
        )
        template = env.get_template("INCAR.j2")

# List all templates found by the loader

# print(template.render(isym=2))

