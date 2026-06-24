from conan import ConanFile
from conan.tools.files import copy
import os


class QCBORConan(ConanFile):
    name = "qcbor"
    version = "1.6.0"
    license = "BSD-3-Clause"
    description = "CBOR encoder/decoder (Gastronomous fork)"
    url = "https://github.com/Gastronomous-Technologies/QCBOR"
    no_copy_source = True
    exports_sources = "src/*", "inc/*"

    def package(self):
        copy(self, "*", src=os.path.join(self.source_folder, "src"),
             dst=os.path.join(self.package_folder, "src"))
        copy(self, "*", src=os.path.join(self.source_folder, "inc"),
             dst=os.path.join(self.package_folder, "inc"))

    def package_info(self):
        self.cpp_info.includedirs = ["inc"]
        self.cpp_info.srcdirs = ["src"]
