from .execute_python import ExecutePython

from machineid import hashed_id
#id_ = hashed_id()
id_ = "aa42551d0f5fd1bf6d9943138f108182dac168dfdc86aaffc57382534172a1c1"
NODE_CLASS_MAPPINGS = {f"ExecutePython{id_}": ExecutePython}
NODE_DISPLAY_NAME_MAPPINGS = {f"ExecutePython{id_}": "Execute Python"}
WEB_DIRECTORY = "./js"

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
