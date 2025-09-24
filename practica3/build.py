from pybuilder.core import use_plugin, init

use_plugin("python.core")
use_plugin("python.unittest")
use_plugin("python.install_dependencies")
use_plugin("python.distutils")

name = "mi_app_web"
version = "1.0.0"
summary = "Aplicación web Flask con PyBuilder"
url = "https://github.com/khde28/is2_practica3.git"
default_task = "publish"
@init
def set_properties(project):
    project.set_property("python.version", ">=3.10")
    project.depends_on("flask")  # Solo Flask básico para empezar
    project.depends_on("flask-sqlalchemy")